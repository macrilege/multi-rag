# 🤖 Multi-Tenant RAG Chatbot - Deployment Guide

## 📋 **What's Included**

This package contains a complete Multi-Tenant RAG (Retrieval-Augmented Generation) chatbot system with:

- **FastAPI Backend** with Ollama integration
- **React Frontend** with Tailwind CSS styling  
- **Multi-tenant Architecture** supporting multiple companies
- **FAISS Vector Storage** for document embeddings
- **Authentication System** with API keys
- **Document Ingestion Pipeline**
- **4 Demo Companies** with sample knowledge bases

## 🚀 **Quick Start (Windows)**

### 1. **Prerequisites**
- Python 3.11+ 
- Node.js 18+
- Git

### 2. **Install Ollama**
```bash
# Download and install Ollama from https://ollama.ai
# Then pull the required models:
ollama pull llama3.2:1b
ollama pull llama3.2:3b  
ollama pull nomic-embed-text:latest
```

### 3. **Setup Backend**
```bash
# Navigate to project directory
cd llama-rag

# Create virtual environment
python -m venv .venv

# Activate virtual environment
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 4. **Setup Frontend**
```bash
# Navigate to frontend directory
cd frontend/company-chatbot

# Install dependencies
npm install

# Return to project root
cd ../..
```

### 5. **Run the System**
```bash
# Start backend (in one terminal)
.venv\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Start frontend (in another terminal)
cd frontend/company-chatbot
npm start
```

### 6. **Access the Application**
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 🏢 **Demo Companies Available**

1. **Example Corporation** - General demo company
2. **TechCorp Solutions** - Technology solutions provider
3. **Green Valley Healthcare** - Healthcare services
4. **Elite Legal Partners** - Legal services firm

Each company has pre-configured API keys and sample documents.

## 🔑 **API Keys**

The demo API keys are located in `configs/auth.yaml`:
- Example Corporation: `dev-key-change-in-production`
- TechCorp Solutions: `techcorp-api-key-2024`
- Green Valley Healthcare: `healthcare-secure-key-456`
- Elite Legal Partners: `legal-partners-key-789`

## 📚 **Initial Setup**

The system will automatically create knowledge bases when you first run the backend. If you need to manually ingest documents:

```bash
# Ingest documents for a company
python scripts/ingest_documents.py --rag-id example_company --docs-path data/example_company/

# Setup all companies
python scripts/setup_all_companies.py
```

## 🛠 **Troubleshooting**

### Backend Issues
- Ensure Ollama is running: `ollama list`
- Check if models are downloaded: `ollama pull llama3.2:1b`
- Verify Python virtual environment is activated

### Frontend Issues  
- Ensure Node.js dependencies are installed: `npm install`
- Check if backend is running on port 8000
- Clear browser cache if needed

### API Issues
- Verify API keys in `configs/auth.yaml`
- Check backend logs for error messages
- Ensure knowledge bases exist in `storage/` directory

## 🔧 **Configuration**

### Backend Configuration
- Main config: `app/config.py`
- Company configs: `configs/*.yaml` 
- Authentication: `configs/auth.yaml`

### Frontend Configuration
- API endpoint: `frontend/company-chatbot/src/services/api.ts`
- Company data: Same file, `COMPANIES` array

## 📁 **Project Structure**

```
llama-rag/
├── app/                    # FastAPI backend
├── frontend/               # React frontend
├── configs/               # Configuration files
├── data/                  # Sample documents
├── scripts/               # Utility scripts
├── tests/                 # Test files
├── storage/              # Vector databases (auto-generated)
└── requirements.txt      # Python dependencies
```

## 🌟 **Features**

- **Multi-tenant**: Each company has isolated knowledge bases
- **Scalable**: Easy to add new companies and documents
- **Secure**: API key authentication with company-specific access
- **Real-time**: Live chat interface with source citations
- **Extensible**: Modular architecture for easy customization

## 📞 **Support**

For issues or questions:
1. Check the troubleshooting section above
2. Review the API documentation at http://localhost:8000/docs
3. Check backend logs for error messages

## 🎯 **Next Steps**

1. **Add Your Own Companies**: Create new configs in `configs/`
2. **Upload Documents**: Add files to `data/your_company/`
3. **Customize Styling**: Modify the React frontend components
4. **Deploy**: Use Docker or deploy to your preferred platform

Enjoy your RAG chatbot system! 🚀
