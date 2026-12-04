@echo off
cd /d "%~dp0"
start "Ashura API" cmd /k ".venv\Scripts\python.exe -m uvicorn app.main:app --reload"
timeout /t 5 /nobreak >nul
start http://127.0.0.1:8000/docs