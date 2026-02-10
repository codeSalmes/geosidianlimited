@echo off
REM Geosidian Website & Email Server Startup Script for Windows

echo.
echo ======================================================
echo Geosidian Website & Email Server Startup
echo ======================================================
echo.

REM Check if .env file exists
if not exist ".env" (
    echo WARNING: .env file not found!
    echo Creating .env file...
    (
        echo GMAIL_EMAIL=geosidianx@gmail.com
        echo GMAIL_PASSWORD=your_16_character_app_password_here
    ) > .env
    echo Created .env file - please edit it with your Gmail credentials
    pause
)

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo ✓ Python found

REM Check if requirements are installed
pip list | find /i "flask" >nul
if %errorlevel% neq 0 (
    echo Installing dependencies...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
    echo ✓ Dependencies installed
) else (
    echo ✓ Dependencies already installed
)

echo.
echo ======================================================
echo Starting Geosidian Server...
echo ======================================================
echo.
echo Open your browser to: http://localhost:5000
echo.

python app.py

pause
