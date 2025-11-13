@echo off
REM Startup script for Windows

echo 🚀 Starting Emotion Recognition API on Localhost...
echo.

REM สร้าง virtual environment
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt

REM Check if model exists
if not exist "emotion_recognition_model.keras" (
    echo ❌ Error: Model file not found!
    echo Please make sure emotion_recognition_model.keras is in the current directory.
    exit /b 1
)

echo.
echo ✅ All dependencies installed!
echo.
echo ======================================================================
echo 🌐 Starting Flask API Server...
echo ======================================================================
echo.

REM Run Flask app
python flask_app.py
