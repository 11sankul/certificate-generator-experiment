@echo off
setlocal ENABLEDELAYEDEXPANSION

REM Start backend in a new window
start "backend" cmd /c "cd /d %~dp0backend && if not exist venv (python -m venv venv) && call venv\Scripts\activate && pip install -r requirements.txt && python app.py"

REM Start frontend in a new window
start "frontend" cmd /c "cd /d %~dp0frontend && npm install && npm run dev"

echo Backend running at http://localhost:5000
echo Frontend running at http://localhost:5173
exit /b 0


