@echo off
echo 🤖 Starting Crypto Trading Bot Auto Trader...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Check if .env file exists
if not exist ".env" (
    echo ❌ .env file not found
    echo Please create a .env file with your GROQ_API_KEY
    pause
    exit /b 1
)

REM Install dependencies if needed
echo 📦 Checking dependencies...
pip install -r requirements.txt

echo.
echo 🚀 Starting Auto Trader...
echo Press Ctrl+C to stop
echo.

python run_auto_trader.py

pause 