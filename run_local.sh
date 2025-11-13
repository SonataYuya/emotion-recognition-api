#!/bin/bash
# Startup script for running on Localhost

echo "🚀 Starting Emotion Recognition API on Localhost..."
echo ""

# สร้าง virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Check if model exists
if [ ! -f "emotion_recognition_model.keras" ]; then
    echo "❌ Error: Model file not found!"
    echo "Please make sure emotion_recognition_model.keras is in the current directory."
    exit 1
fi

echo ""
echo "✅ All dependencies installed!"
echo ""
echo "="*70
echo "🌐 Starting Flask API Server..."
echo "="*70
echo ""

# Run Flask app
python flask_app.py
