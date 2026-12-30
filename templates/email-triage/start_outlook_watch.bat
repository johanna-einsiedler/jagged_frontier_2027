@echo off
rem Double-click to start the watcher. Classic Outlook must be open and the local model must run.
cd /d "%~dp0"
uv run outlook_watch.py
pause
