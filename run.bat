@echo off
echo 🚀 AI Knowledge Base Bot - Windows Deployment
echo ==============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo ✅ Python detected
echo.

REM Run the deployment script
echo 🔧 Starting deployment...
python deploy.py

echo.
echo 🎉 Deployment complete!
pause
