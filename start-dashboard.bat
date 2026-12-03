@echo off
cd /d "%~dp0"
echo Starting NetPulse dashboard...
where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Install Python 3 and try again.
  pause
  exit /b 1
)
echo.
echo Keep this window open while using the dashboard.
echo Wait until you see: NetPulse dashboard server running at http://localhost:8000
echo Then open your browser and visit http://localhost:8000
echo.
python server.py
pause
