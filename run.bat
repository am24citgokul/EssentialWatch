@echo off
TITLE EssentialWatch Controller
echo ==================================================
echo      ESSENTIALWATCH - PRODUCTION STARTUP
echo ==================================================

echo 1. Activating Virtual Environment...
if exist ".venv\Scripts\activate.bat" (
    call .\.venv\Scripts\activate.bat
) else (
    echo .venv not found, assuming python is in path...
)

echo.
echo 2. Starting Backend Service (Port 5000)...
start "EssentialWatch Backend" cmd /k "python -m backend.app"

echo.
echo Waiting 5 seconds for backend to boot...
timeout /t 5 >nul

echo.
echo 3. Launching Frontend Dashboard...
streamlit run frontend/app.py

pause
