@echo off
REM ============================================
REM Geosidian Website Backend Startup Script
REM Starts Flask server on http://localhost:5000
REM ============================================

setlocal enabledelayedexpansion

echo.
echo =========================================
echo  Geosidian Website - Backend Server
echo =========================================
echo.

REM Change to the website directory
cd /d "c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT"

REM Check if .env file exists
if not exist ".env" (
    echo ERROR: .env file not found!
    echo.
    echo Please create a .env file by copying .env.example:
    echo   1. Copy .env.example to .env
    echo   2. Fill in your Gmail App Password
    echo   3. Run this script again
    echo.
    echo For help generating a Gmail App Password:
    echo   https://myaccount.google.com/apppasswords
    echo.
    pause
    exit /b 1
)

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.7+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [✓] Python found
echo [✓] .env configuration loaded
echo.

REM Check if Flask is installed
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo [!] Flask not found. Installing dependencies...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
    echo [✓] Dependencies installed
    echo.
)

REM Check if flask-cors is installed
python -c "import flask_cors" >nul 2>&1
if errorlevel 1 (
    echo [!] flask-cors not found. Installing...
    pip install flask-cors
)

REM Check if python-dotenv is installed
python -c "import dotenv" >nul 2>&1
if errorlevel 1 (
    echo [!] python-dotenv not found. Installing...
    pip install python-dotenv
)

echo.
echo =========================================
echo  Starting Flask Backend Server...
echo =========================================
echo.
echo Server will run on: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
echo Note: Keep this window open while using the website
echo.
echo =========================================
echo.

REM Run Flask server
python app.py

if errorlevel 1 (
    echo.
    echo ERROR: Flask server failed to start
    echo.
    echo Possible solutions:
    echo   1. Check that port 5000 is not already in use
    echo   2. Check your .env file for correct Gmail configuration
    echo   3. Run: netstat -ano | findstr :5000 (to see what's using port 5000)
    echo.
    pause
    exit /b 1
)

pause
