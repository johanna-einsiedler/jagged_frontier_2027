"""Talk to a model that runs on this computer (Ollama or LM Studio).

Nothing in this file sends data anywhere else: it only calls http://localhost.
Used by the scripts in this folder; you normally don't need to edit it.
"""
import json
import re
import time
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434"
LMSTUDIO_URL = "http://localhost:1234"


def _request(url, payload=None, timeout=3600):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:  # show the server's own message
        raise RuntimeError(f"{url} answered {e.code}: {e.read().decode()[:500]}") from None


def _reachable(url):
    try:
        _request(url, timeout=3)
        return True
    except Exception:
        return False


class LocalModel:
    """Finds the local server and the model, then answers chat requests."""

    def __init__(self, model=None, prefer="apertus", base_url=None):
        if base_url and not _is_local(base_url):
            raise SystemExit(f"{base_url} is not on this computer. This script only talks to localhost.")
        if base_url and ":11434" not in base_url:
            self.kind, self.url = "openai", base_url.rstrip("/").removesuffix("/v1")
        elif _reachable(f"{base_url or OLLAMA_URL}/api/tags"):
            self.kind, self.url = "ollama", (base_url or OLLAMA_URL).rstrip("/")
        elif _reachable(f"{LMSTUDIO_URL}/v1/models"):
            self.kind, self.url = "openai", LMSTUDIO_URL
        else:
            raise SystemExit(
                "No local model server found.\n"
                "  Ollama: open the Ollama app (or run `ollama serve`).\n"
                "  LM Studio: Developer tab -> Start server.")
        names = self.list_models()
        if model:
            self.model = model
        else:
            hits = [n for n in names if prefer.lower() in n.lower()]
            if not hits:
                raise SystemExit(f"No model with '{prefer}' in its name. Installed: {names}\n"
                                 "Pass the one you want with --model NAME.")
            self.model = hits[0]
        if self.model not in names:
            raise SystemExit(f"Model '{self.model}' is not installed. Installed: {names}")
        where = "Ollama" if self.kind == "ollama" else "LM Studio / OpenAI-compatible server"
        print(f"Using {self.model} via {where} at {self.url} (runs on this computer)")

    def list_models(self):
        if self.kind == "ollama":
            return [m["name"] for m in _request(f"{self.url}/api/tags")["models"]]
        return [m["id"] for m in _request(f"{self.url}/v1/models")["data"]]

    def chat(self, system, user, schema=None, json_mode=False, num_ctx=8192,
             max_tokens=1024, temperature=0.0, seed=1, think=False):
        """Returns (text, info). schema: a JSON schema the answer must follow.
        think=True lets a model with a thinking mode reason before it answers (Ollama only). It is slower,
        and the thinking counts towards max_tokens."""
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        t0 = time.time()
        if self.kind == "ollama":
            body = {"model": self.model, "messages": messages, "stream": False,
                    "options": {"temperature": temperature, "seed": seed,
                                "num_ctx": num_ctx, "num_predict": max_tokens}}
            if schema is not None:
                body["format"] = schema
            elif json_mode:
                body["format"] = "json"
            r = self._ollama_chat(body, think)
            text = r["message"]["content"]
            info = {"prompt_tokens": r.get("prompt_eval_count"),
                    "completion_tokens": r.get("eval_count"),
                    "stopped_early": r.get("done_reason") == "length",
                    "thinking_chars": len(r["message"].get("thinking") or "")}
        else:
            body = {"model": self.model, "messages": messages, "stream": False,
                    "temperature": temperature, "seed": seed, "max_tokens": max_tokens}
            if schema is not None:
                body["response_format"] = {"type": "json_schema", "json_schema": {
                    "name": "answer", "strict": True, "schema": schema}}
            r = _request(f"{self.url}/v1/chat/completions", body)
            choice = r["choices"][0]
            text = choice["message"]["content"] or ""
            usage = r.get("usage") or {}
            info = {"prompt_tokens": usage.get("prompt_tokens"),
                    "completion_tokens": usage.get("completion_tokens"),
                    "stopped_early": choice.get("finish_reason") == "length"}
        info["seconds"] = round(time.time() - t0, 1)
        return _strip_thinking(text), info


    def _ollama_chat(self, body, think=False):
        """Ask with thinking switched off (or on, if asked for); repeat without that setting if the model refuses it."""
        try:
            return _request(f"{self.url}/api/chat", {**body, "think": bool(think)})
        except RuntimeError as e:
            if "think" not in str(e).lower():
                raise
            return _request(f"{self.url}/api/chat", body)


def _is_local(url):
    return re.match(r"^https?://(localhost|127\.0\.0\.1|\[::1\])(:\d+)?(/|$)", url) is not None


def _strip_thinking(text):
    """Remove the reasoning block some models (Apertus 1.5, Qwen) put before the answer."""
    text = re.sub(r"<\|inner_prefix\|>.*?<\|inner_suffix\|>", "", text, flags=re.S)
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    return text.strip()


def parse_json(text):
    """Read a JSON object from a model answer, tolerating code fences and stray text."""
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end <= start:
            raise
        return json.loads(text[start:end + 1])
