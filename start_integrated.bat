@echo off
REM Integrated RAG System Launcher for Windows
REM This script manages Ollama, Backend, and Frontend in one coordinated setup

echo 🤖 Multi-Tenant RAG Chatbot - Integrated Setup
echo ==================================================

REM Activate virtual environment
echo 📦 Activating virtual environment...
call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    echo Please run: python -m venv .venv
    pause
    exit /b 1
)

REM Install Python dependencies if needed
if not exist ".venv\Lib\site-packages\fastapi" (
    echo 📦 Installing Python dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install Python dependencies
        pause
        exit /b 1
    )
)

REM Run the integrated system
echo 🚀 Starting integrated RAG system...
python integrated_setup.py

echo.
echo 👋 Goodbye!
pause
