@echo off
REM Legal Buddy - Run Application Script for Windows

echo.
echo ============================================
echo   Legal Buddy - Starting Application
echo ============================================
echo.

REM Check if we're in the right directory
if exist "backend\app.py" (
    echo ✓ Project structure verified
) else (
    echo ✗ Error: app.py not found
    echo Please run this script from the project root directory
    pause
    exit /b 1
)

REM Check if .env file exists
if exist ".env" (
    echo ✓ Configuration file found
) else (
    echo ✗ Warning: .env file not found
    echo Creating .env from template...
    if exist ".env.example" (
        copy .env.example .env
        echo ! Please update .env with your GOOGLE_API_KEY
        echo ! Get it from: https://aistudio.google.com/app/apikey
        echo.
    )
)

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ✗ Error: Python not found
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo ✓ Python found: 
python --version

REM Check if dependencies are installed
pip show flask >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo Installing dependencies...
    cd backend
    pip install -r requirements.txt
    cd ..
) else (
    echo ✓ Dependencies already installed
)

echo.
echo ============================================
echo   Starting Flask Application
echo ============================================
echo.
echo Application will be available at:
echo   http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

cd backend
python app.py

pause
