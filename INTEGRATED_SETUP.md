# 🚀 Integrated RAG System Setup Guide

## 📋 **One Virtual Environment Solution**

This integrated setup manages **Ollama**, **Backend**, and **Frontend** coordination from a single Python virtual environment.

## 🎯 **Quick Start (All-in-One)**

### 1. **Prerequisites**
```bash
# Install these on your system:
# - Python 3.11+
# - Node.js 18+
# - Ollama (from https://ollama.ai)
```

### 2. **One-Command Setup**
```bash
# Windows
.\start_integrated.bat

# Linux/Mac  
./start_integrated.sh
```

That's it! The script will:
- ✅ Create/activate virtual environment
- ✅ Install Python dependencies
- ✅ Start Ollama service
- ✅ Download required models
- ✅ Install frontend dependencies
- ✅ Start backend server (port 8000)
- ✅ Start frontend server (port 3000)
- ✅ Open browser automatically

## 🔧 **Manual Control**

If you prefer manual control, you can also use the Python script directly:

```bash
# Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run integrated system
python integrated_setup.py
```

## 🌟 **Features of Integrated Setup**

### **Automated Management**
- 🤖 **Auto-starts Ollama** service if not running
- 📥 **Auto-downloads models** (llama3.2:1b, nomic-embed-text)
- 📦 **Auto-installs dependencies** (Python + Node.js)
- 🔄 **Process coordination** - starts services in correct order
- 🛡️ **Health checks** - verifies each service before proceeding

### **Unified Control**
- ⌨️ **Single command** to start everything
- 🛑 **Ctrl+C** to stop all services
- 📊 **Status monitoring** of all processes
- 🔄 **Auto-restart** failed processes
- 🌐 **Auto-opens browser** when ready

### **Developer Friendly**
- 📝 **Detailed logging** of each step
- ⚡ **Hot reload** for both backend and frontend
- 🎯 **Port management** - avoids conflicts
- 🔍 **Error handling** with helpful messages

## 📁 **Project Structure**

```
llama-rag/
├── integrated_setup.py          # 🚀 Main integrated launcher
├── start_integrated.bat         # 🖥️  Windows launcher
├── start_integrated.sh          # 🐧 Linux/Mac launcher
├── requirements.txt             # 📦 Python dependencies
├── .venv/                       # 🐍 Virtual environment
├── app/                         # 🔧 FastAPI backend
├── frontend/company-chatbot/    # ⚛️  React frontend
├── configs/                     # ⚙️  Configuration files
└── data/                        # 📄 Sample documents
```

## 🔑 **Environment Variables (Optional)**

Create `.env` file for customization:

```bash
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:1b
EMBEDDING_MODEL=nomic-embed-text

# Server Configuration
API_HOST=0.0.0.0
API_PORT=8000
FRONTEND_PORT=3000

# Development
DEBUG=true
AUTO_RELOAD=true
OPEN_BROWSER=true
```

## 🎮 **Available Commands**

### **Integrated Launcher**
```bash
python integrated_setup.py                    # Start everything
python integrated_setup.py --project-root .   # Specify project root
```

### **Service Control**
```bash
# Check Ollama status
ollama list

# Check backend health
curl http://localhost:8000/health

# Check frontend
curl http://localhost:3000
```

## 🏢 **Demo Companies & API Keys**

All companies are pre-configured and ready to use:

| Company | API Key | Description |
|---------|---------|-------------|
| Example Corporation | `dev-key-change-in-production` | General demo |
| TechCorp Solutions | `techcorp-api-key-2024` | Technology services |
| Green Valley Healthcare | `healthcare-secure-key-456` | Healthcare |
| Elite Legal Partners | `legal-partners-key-789` | Legal services |

## 📱 **Access URLs**

Once started, access your system at:

- **🌐 Frontend:** http://localhost:3000
- **🔧 Backend API:** http://localhost:8000  
- **📚 API Documentation:** http://localhost:8000/docs
- **🤖 Ollama Service:** http://localhost:11434

## 🛠 **Troubleshooting**

### **Common Issues**

**❌ "Ollama not found"**
```bash
# Install Ollama from https://ollama.ai
# Then restart the integrated setup
```

**❌ "Port already in use"**
```bash
# Check what's using the port
netstat -ano | findstr :8000  # Windows
lsof -i :8000                 # Linux/Mac

# Kill the process or change ports in .env
```

**❌ "Frontend dependencies failed"**
```bash
# Clear npm cache and try again
cd frontend/company-chatbot
npm cache clean --force
npm install
```

**❌ "Models not downloading"**
```bash
# Manual model download
ollama pull llama3.2:1b
ollama pull nomic-embed-text
```

### **Reset Everything**
```bash
# Stop all services
# Ctrl+C in the integrated launcher

# Clean installation
rm -rf .venv node_modules
rm -rf frontend/company-chatbot/node_modules
rm -rf storage/

# Restart
.\start_integrated.bat  # Windows
./start_integrated.sh   # Linux/Mac
```

## 🎯 **Next Steps**

1. **Test the System:** Visit http://localhost:3000 and try each company
2. **Add Your Company:** Modify `configs/auth.yaml` and add your data
3. **Customize:** Edit the React components or FastAPI endpoints
4. **Deploy:** Use Docker or your preferred deployment method

## 💡 **Benefits of Integrated Setup**

- 🚀 **Faster Development** - One command starts everything
- 🔄 **Consistent Environment** - All dependencies managed together
- 🛡️ **Error Prevention** - Automatic service coordination
- 📦 **Easy Distribution** - Share the complete setup easily
- 🎯 **Production Ready** - Same setup for dev and production

Enjoy your streamlined RAG development experience! 🎉
