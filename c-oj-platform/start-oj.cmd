@echo off
rem Start the local C-OJ server (ASCII only; see AGENTS.md)
cd /d "%~dp0"
python oj.py %*
pause
