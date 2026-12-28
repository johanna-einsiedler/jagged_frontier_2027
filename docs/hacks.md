---
title: "Small AI hacks"
---

# Small AI hacks

Twelve small habits that make an AI assistant more useful for research work. Each one takes about three minutes to try. Use a real task of your own: a paragraph, a paper, a script.

No magic words here. Studies of popular tricks (offering a tip, threatening the model, “you are a world-class expert”) find that they do little on average. What helps is giving the assistant better material and checking what it gives back.

| # | Hack | Use it when |
| --- | --- | --- |
| 1 | Comment on the spot | the assistant wrote a document and one part is wrong |
| 2 | Connect it to your documents | you copy text back and forth |
| 3 | A role for perspective | you want a critic or a different reader |
| 4 | Teach it how you write | drafts don’t sound like you |
| 5 | Let it interview you first | the first answer misses the point |
| 6 | Give it the source | you need facts, numbers or references |
| 7 | Second opinion from a fresh chat | a long chat keeps agreeing with you |
| 8 | Standing instructions | you explain the same things in every chat |
| 9 | Hints, not answers | you want to learn the thing, not only get it done |
| 10 | Cross-check with another model | the result matters |
| 11 | Plan, then do | the job is too big for one request |
| 12 | Talk and screenshot | typing the context takes too long |

## 1 · Comment on the spot

When the assistant has written a document for you, put your feedback where it belongs instead of describing the place in the chat. It then changes that spot and leaves the rest alone.

<div class="do" markdown="1">

1. Ask for a draft as a document: “Write a one-page summary of my project as a doc.”
2. In the document, select one sentence, click the comment icon and write what is wrong, for example “too strong, we only have correlational evidence”.
3. In Claude, make sure **Send to Claude** is ticked before you send the comment. Without the tick it is only a note.

</div>

<div class="check" markdown="1">

- Only the passage you marked should change. Read it again; the rest should be as before.
- In ChatGPT and Gemini the same idea works in the canvas: select the passage and ask for the change there.

</div>

## 2 · Connect it to your documents

Let the assistant work where your text lives, so that you stop copying passages back and forth.

<div class="do" markdown="1">

- **A LaTeX paper in Overleaf:** a coding agent edits a copy of the project on your laptop, and Git carries the changes to Overleaf. Step by step: [Work on your Overleaf paper with a coding agent](overleaf-git.html).
- **A Google Doc:** in Claude, open **Plugins** in the sidebar, search for **Google Docs** and connect it. Then paste the document’s link into a chat. ChatGPT and Gemini have their own ways into Google Docs.

</div>

<div class="check" markdown="1">

- The assistant can then read the whole project or document, including your co-authors’ text. Ask them first.
- Set it up so that it asks before it changes anything, and look at every change before your co-authors see it.

</div>

## 3 · A role for perspective, not for accuracy

A role changes what the assistant pays attention to. It does not make the answer more correct: in a test on graduate-level questions, expert roles such as “you are a physics expert” did not reliably improve accuracy, and roles such as “a young child” often made it worse (Basil et al., 2025).

<div class="do" markdown="1">

1. Paste a paragraph or an abstract of yours.
2. Ask: “You are reviewer 2 at a journal in my field and sceptical about this kind of study. Which three objections do you raise first?”
3. Then: “Now you are a first-year student from another field. Which sentences do you not understand?”

</div>

<div class="check" markdown="1">

- Use roles for readers and critics. Don’t expect “you are a world-class statistician” to produce better statistics.
- The objections are a list of things to check, not a verdict on your paper.

</div>

## 4 · Teach it how you write

A short description of your style, made from your own texts and saved, so that drafts sound like you and not like a chatbot.

<div class="do" markdown="1">

1. Paste three texts that you wrote and like: an email, an abstract, a paragraph.
2. Ask: “Describe how I write in ten concrete rules: sentence length, typical words, how I open and close, what I never do.”
3. Read the rules and correct what is wrong. Then save them. In Claude: “Save these rules as a skill called my-writing-style”, then click **Save skill** (or **Save plugin**) on the card that appears. In ChatGPT or Gemini: put the rules into a project, a custom GPT or a Gem.
4. Test it: “In my style, write a three-sentence email that declines a review request.”

</div>

<div class="check" markdown="1">

- Do you recognise yourself in the rules? If a draft still sounds wrong, say what is off and have the rules updated.
- Your sample texts go to the provider. Use your own writing, not emails other people sent you.

</div>

## 5 · Let it interview you first

The assistant usually starts writing with half the information it needs. Make it ask before it answers.

<div class="do" markdown="1">

1. Describe your task in one sentence and add: “Before you start, ask me the three to five questions whose answers would change your result most. Ask them one at a time.”
2. Answer briefly. Then let it do the task.

</div>

<div class="check" markdown="1">

- Good questions are about your task. If they are generic (“What is your goal?”), say so and ask for sharper ones.
- No study stands behind this one. Try the same task with and without the interview and compare.

</div>

## 6 · Give it the source

Don’t let the assistant answer from memory. Attach the paper or the data, and ask for word-for-word quotes with page numbers. References from memory are the weak point: in one experiment, about one in five of the citations GPT-4o produced did not exist (Linardon et al., 2025).

<div class="do" markdown="1">

1. Attach a PDF you know well.
2. Ask: “Using only this PDF: what was the sample size, and how were participants recruited? Quote the sentence word for word and give the page.”
3. Look up one of the quotes in the PDF.

</div>

<div class="check" markdown="1">

- A quote you cannot find is a warning sign for the whole answer.
- With long documents, put the document first and your question last.
- Never take a reference list from the assistant’s memory. Let it search, or give it your own reference file, and open every reference.

</div>

## 7 · Second opinion from a fresh chat

In a long chat the assistant has your whole story in front of it and tends to agree with you. A new chat sees only the result.

<div class="do" markdown="1">

1. Open a new chat. If your tool remembers earlier chats, use a temporary or incognito chat.
2. Paste only the result, not the story behind it: “Here is an analysis plan. What are its three weakest points? Quote the sentence for each.”

</div>

<div class="check" markdown="1">

- Ask, don’t tell. “Is this claim supported?” gets a more honest answer than “I’m convinced that …, help me sharpen it.” In a 2026 study by the UK AI Security Institute, models flattered users far less when the same content came as a question instead of a statement.
- Compare with what the long chat said about the same text.

</div>

## 8 · Standing instructions

Who you are, what you work on, what you always want and what you never want: written once, used in every chat.

<div class="do" markdown="1">

1. Write five lines, for example: “I am a postdoc in sociology. I write for journal readers. Use British spelling. Say so when you are not sure. Never invent a reference.”
2. Put them where your tool keeps them. Claude: **Settings**, then **Your Claude**, or the instructions of a project. ChatGPT: custom instructions, or a project. Gemini: a Gem.
3. Open a new chat and try a small task. Did it follow them?

</div>

<div class="check" markdown="1">

- Write in a normal voice and say why a rule exists. Anthropic’s prompting guide says that capital letters and “YOU MUST” make its recent models overdo things.
- This is the first step towards your own assistant: see the use case [Build your own project management assistant](walkthrough.html).

</div>

## 9 · Hints, not answers, when you want to learn

An assistant that does the task for you can keep you from learning it. In an Anthropic experiment, developers who learned a new programming library with AI help scored 50% on a quiz about it; those who worked without AI scored 67%. The AI group was not significantly faster (Shen and Tamkin, 2026). In a school study, a tutor version that gave hints instead of answers largely removed this kind of harm (Bastani et al., 2025).

<div class="do" markdown="1">

1. Pick something you are learning right now: a method, a package, a theory.
2. Ask: “I am learning this. Don’t give me the solution. Ask me what I think the next step is, give me a hint if I am stuck, and explain why after I have tried.”
3. Or switch on the built-in mode: Study Mode in ChatGPT, learning mode in Claude, Guided Learning in Gemini.

</div>

<div class="check" markdown="1">

- It is slower. That is the price of learning.
- A rule of thumb: delegate what you can already do, and use hints for what you are supposed to learn.

</div>

## 10 · Cross-check with a model from a different company

A fresh chat forgets the conversation, but it is still the same model, and models tend to rate their own kind of text highly. A model from another company brings different habits. The evidence here is weaker than for the other hacks: it comes from tests in which models judge models, not from studies of real users.

<div class="do" markdown="1">

1. Take a paragraph that an AI helped you write.
2. Paste it into a model from another company: “Find factual errors, unsupported claims and missing caveats. Quote the exact sentence for each.”
3. Where the two models disagree, look it up yourself.

</div>

<div class="check" markdown="1">

- Two models that agree can both be wrong: they learned from much of the same text.
- Your text now goes to a second provider. For anything sensitive, a model on your own laptop can be the second reader.

</div>

## 11 · Plan, then do

For a big job, ask for a plan first, correct it, and then run one step at a time. You decide what gets done; the assistant does the steps.

<div class="do" markdown="1">

1. Ask: “I want to restructure the discussion section of my paper. Before you write anything, propose a five-step plan and wait for my OK.”
2. Change the plan until it is yours.
3. Say: “Do step 1 only.” Read the result before you go on.

</div>

<div class="check" markdown="1">

- Plan the work, not the model’s thinking: say what should come out of each step, not how to reason.
- Coding agents such as Claude Code and Codex have a plan mode for this.
- The support is older research and vendor advice, with no recent controlled test. Judge it on your own work.

</div>

## 12 · Talk, don’t type; screenshot, don’t describe

Speaking is faster than typing, so you give more context. A screenshot shows the error message, table or figure exactly as it is.

<div class="do" markdown="1">

1. Press the microphone in the message box, or use your laptop’s dictation (Windows: Windows key + H; Mac: **Edit**, then **Start Dictation**).
2. Talk for one minute: what your project is, where you are stuck, what a good answer would look like. End with one clear request.
3. Take a screenshot of a figure from your paper and paste it in: “What would a sceptical reader misread in this figure?”

</div>

<div class="check" markdown="1">

- Look at the screenshot before you send it: names, emails or participant data in the background go along.
- In a lab test on phones, speaking was about three times as fast as typing (Ruan et al., 2017). Whether spoken prompts lead to better answers has not been tested.

</div>

## Sources

**Studies**

- Introduction: Meincke, Mollick, Mollick and Shapiro (2025). [Prompting Science Report 3: I’ll pay you or I’ll kill you – but will you care?](https://arxiv.org/abs/2508.00614) Tips and threats, tested on multiple-choice questions.
- Hack 3: Basil, Shapiro, Shapiro, Mollick, Mollick and Meincke (2025). [Prompting Science Report 4: Playing Pretend: Expert Personas Don’t Improve Factual Accuracy](https://arxiv.org/abs/2512.05858). Six models, multiple-choice questions.
- Hack 6: Linardon et al. (2025). [Influence of topic familiarity and prompt specificity on citation fabrication in mental health research using large language models](https://mental.jmir.org/2025/1/e80371). JMIR Mental Health 12, e80371. GPT-4o, 176 citations, 35 of them fabricated.
- Hack 7: UK AI Security Institute (2026). [Ask don’t tell: reducing sycophancy in large language models](https://www.aisi.gov.uk/blog/ask-dont-tell-reducing-sycophancy-in-large-language-models-2). arXiv 2602.23971. GPT-4o, GPT-5 and Claude Sonnet 4.5.
- Hack 9: Shen and Tamkin (2026). [How AI impacts skill formation](https://arxiv.org/abs/2601.20245), with a [summary by Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills). Bastani et al. (2025). [Generative AI without guardrails can harm learning](https://www.pnas.org/doi/10.1073/pnas.2422633122). PNAS 122(26).
- Hack 10: Wataoka, Takahashi and Ri (2024). [Self-preference bias in LLM-as-a-judge](https://arxiv.org/abs/2410.21819). Li et al. (2024). [From crowdsourced data to high-quality benchmarks: Arena-Hard and BenchBuilder pipeline](https://arxiv.org/abs/2406.11939).
- Hack 11: Zhou et al. (2023). [Least-to-most prompting enables complex reasoning in large language models](https://arxiv.org/abs/2205.10625). Wu, Terry and Cai (2022). [AI Chains](https://arxiv.org/abs/2110.01691).
- Hack 12: Ruan et al. (2017). [Comparing speech and keyboard text entry for short messages in two languages on touchscreen phones](https://arxiv.org/abs/1608.07323).

Most of these studies used test questions and models that are one or two generations old. Treat every hack as worth testing on your own work, not as proven.

**Tool facts (checked 28 December 2026)**

- Comments on artifacts and documents in Claude: [Share artifacts](https://support.claude.com/en/articles/9547008-share-artifacts).
- Skills in Claude: [How to use skills](https://claude.com/docs/skills/how-to).
- Your saved instructions in Claude: [help page](https://support.claude.com/en/articles/10185728).
- Voice and dictation in Claude: [Voice mode](https://support.claude.com/en/articles/11101966).
- Normal wording instead of capital letters, and document first, question last: [Anthropic’s prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).

Menu names in ChatGPT and Gemini were not checked for this page and change often. Hacks 5 and 11 rest on practice and vendor advice, not on a controlled study.
