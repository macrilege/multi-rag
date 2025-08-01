#!/bin/bash
# Integrated RAG System Launcher for Linux/Mac
# This script manages Ollama, Backend, and Frontend in one coordinated setup

echo "🤖 Multi-Tenant RAG Chatbot - Integrated Setup"
echo "=================================================="

# Activate virtual environment
echo "📦 Activating virtual environment..."
source .venv/bin/activate
if [ $? -ne 0 ]; then
    echo "❌ Failed to activate virtual environment"
    echo "Please run: python -m venv .venv"
    exit 1
fi

# Install Python dependencies if needed
if [ ! -d ".venv/lib/python*/site-packages/fastapi" ]; then
    echo "📦 Installing Python dependencies..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install Python dependencies"
        exit 1
    fi
fi

# Run the integrated system
echo "🚀 Starting integrated RAG system..."
python integrated_setup.py

echo ""
echo "👋 Goodbye!"
