@echo off
echo ============================================
echo   AI-VAOM - Starting Backend and Frontend
echo ============================================
echo.

echo Cleaning up old processes...
taskkill /F /IM node.exe >nul 2>&1
taskkill /F /IM python.exe >nul 2>&1
echo.

echo [1/2] Starting Backend (FastAPI on port 8000)...
cd /d d:\Hackathon\ai-vaom\backend
start "AI-VAOM Backend" cmd /k ".venv\Scripts\uvicorn.exe app.main:app --reload --host 0.0.0.0 --port 8000"

echo [2/2] Starting Frontend (Next.js on port 3001)...
cd /d d:\Hackathon\ai-vaom\frontend
start "AI-VAOM Frontend" cmd /k "set PORT=3001 && npm run dev"

echo.
echo ============================================
echo   Both servers are starting!
echo   Backend:  http://localhost:8000
echo   Frontend: http://localhost:3001
echo   Voice:    http://localhost:3001/voice
echo ============================================
echo.
echo Press any key to open the Voice Console...
pause >nul
start http://localhost:3001/voice
