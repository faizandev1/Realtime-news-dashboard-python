@echo off
title Faizan News
color 0B
echo.
echo  ============================================
echo    Faizan News  - AI-Powered News Dashboard
echo  ============================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo  ERROR: Python not found!
    echo.
    echo  Please install Python from: https://www.python.org/downloads/
    echo  IMPORTANT: Check the box "Add Python to PATH" during install
    echo.
    pause & exit /b 1
)

echo  Installing packages (first run only)...
pip install flask feedparser requests python-dateutil --quiet
if errorlevel 1 (
    echo  Retrying with user flag...
    pip install flask feedparser requests python-dateutil --user --quiet
)

echo.
echo  Starting Faizan News...
echo  Your browser will open automatically.
echo  Press Ctrl+C here to stop the server.
echo.
python app.py

if errorlevel 1 (
    echo.
    echo  Something went wrong. Error details above.
    pause
)
