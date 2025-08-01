@echo off
cls
echo.
echo ========================================
echo    🚀 RAG CHATBOT - ONE CLICK LAUNCH
echo ========================================
echo.

REM Check if we're in the right directory
if not exist "app\main.py" (
    echo ❌ ERROR: Run this from the llama-rag project directory
    echo.
    echo Current directory: %CD%
    echo Expected files: app\main.py, frontend\company-chatbot\package.json
    echo.
    pause
    exit /b 1
)

echo 📍 Project found: %CD%
echo.

REM Step 1: Check Python
echo 🐍 Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Install Python 3.11+ from python.org
    pause
    exit /b 1
)
echo ✅ Python OK

REM Step 2: Check Node.js
echo 📦 Checking Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js not found! Install Node.js 18+ from nodejs.org
    pause
    exit /b 1
)
echo ✅ Node.js OK

REM Step 3: Check/Create Virtual Environment
echo 🔧 Setting up Python environment...
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)
echo ✅ Virtual environment activated

REM Step 4: Install Python dependencies
echo 📥 Installing Python packages...
pip install -r requirements.txt --quiet
echo ✅ Python packages installed

REM Step 5: Install frontend dependencies
echo 📥 Installing frontend packages...
cd frontend\company-chatbot
if not exist "node_modules" (
    echo This may take a few minutes...
    npm install --silent
)
cd ..\..
echo ✅ Frontend packages installed

REM Step 6: Check Ollama
echo 🤖 Checking Ollama...
ollama --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Ollama not found!
    echo.
    echo Please install Ollama from: https://ollama.ai
    echo Then run this script again.
    pause
    exit /b 1
)

REM Check if Ollama is running
curl -s http://localhost:11434/api/version >nul 2>&1
if errorlevel 1 (
    echo 🚀 Starting Ollama service...
    start /b ollama serve
    timeout /t 5 /nobreak >nul
)
echo ✅ Ollama service running

REM Step 7: Check/Download models
echo 📥 Checking required models...
echo Downloading required models (this ensures they're always available)...
ollama pull llama3.2:1b
ollama pull nomic-embed-text
echo ✅ Models ready

REM Step 8: Launch everything
echo.
echo ========================================
echo    🚀 LAUNCHING ALL SERVICES
echo ========================================
echo.

echo 🔧 Starting backend server (port 8000)...
start "RAG Backend" cmd /c "cd /d %CD% && .venv\Scripts\activate && python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

echo ⚛️ Starting frontend server (port 3000)...
start "RAG Frontend" cmd /c "cd /d %CD%\frontend\company-chatbot && npm start"

echo.
echo ========================================
echo    ✅ EVERYTHING IS STARTING UP!
echo ========================================
echo.
echo 🌐 Frontend will open at: http://localhost:3000
echo 🔧 Backend API available at: http://localhost:8000
echo 📚 API Documentation at: http://localhost:8000/docs
echo.
echo 🏢 Demo Companies Available:
echo   • Example Corporation
echo   • TechCorp Solutions  
echo   • Green Valley Healthcare
echo   • Elite Legal Partners
echo.
echo ⏱️ Please wait 30-60 seconds for everything to start...
echo 🌐 Your browser will open automatically when ready
echo.
echo ⌨️ To stop everything: Close this window and the two server windows
echo.

REM Wait a bit then open browser
timeout /t 30 /nobreak >nul
start http://localhost:3000

echo 🎉 RAG Chatbot System is now running!
echo.
pause
