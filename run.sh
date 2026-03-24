#!/bin/bash
# Legal Buddy - Run Application Script for Linux/Mac

echo ""
echo "============================================"
echo "  Legal Buddy - Starting Application"
echo "============================================"
echo ""

# Check if we're in the right directory
if [ -f "backend/app.py" ]; then
    echo "✓ Project structure verified"
else
    echo "✗ Error: app.py not found"
    echo "Please run this script from the project root directory"
    exit 1
fi

# Check if .env file exists
if [ -f ".env" ]; then
    echo "✓ Configuration file found"
else
    echo "✗ Warning: .env file not found"
    echo "Creating .env from template..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "! Please update .env with your GOOGLE_API_KEY"
        echo "! Get it from: https://aistudio.google.com/app/apikey"
        echo ""
    fi
fi

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "✗ Error: Python not found"
    echo "Please install Python 3.8+ from https://www.python.org"
    exit 1
fi

echo "✓ Python found:"
python3 --version

# Check if dependencies are installed
if ! python3 -c "import flask" 2>/dev/null; then
    echo ""
    echo "Installing dependencies..."
    cd backend
    pip install -r requirements.txt
    cd ..
else
    echo "✓ Dependencies already installed"
fi

echo ""
echo "============================================"
echo "  Starting Flask Application"
echo "============================================"
echo ""
echo "Application will be available at:"
echo "  http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

cd backend
python3 app.py
