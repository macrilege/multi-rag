#!/usr/bin/env python3
"""
Quick start script for the RAG system demonstration.
"""

import sys
from pathlib import Path

# Add app to path
sys.path.append(str(Path(__file__).parent))

from app.core.rag_service import RAGService
from app.config import settings


def main():
    """Demonstrate the RAG system with example company."""
    print("🚀 Ollama RAG Chatbot - Quick Start Demo")
    print("=" * 50)
    
    try:
        # Initialize RAG service
        print("📋 Initializing RAG service...")
        rag_service = RAGService()
        
        # Check if example company exists
        available_rag_ids = rag_service.list_available_rag_ids()
        
        if "example_company" not in available_rag_ids:
            print("❗ Example company not found. Please run setup first:")
            print("   python scripts/setup_company.py --rag-id 'example_company' --name 'Example Corporation'")
            print("   python scripts/ingest_documents.py --rag-id 'example_company' --docs-path 'data/example_company/'")
            return
        
        # Test query
        print("💬 Testing query with example company...")
        query = "What is our return policy?"
        print(f"Query: {query}")
        print("-" * 50)
        
        response, sources = rag_service.query_rag(
            rag_id="example_company",
            user_query=query
        )
        
        print("Response:")
        print(response)
        print("\n" + "-" * 30)
        print(f"Sources used ({len(sources)}):")
        for i, source in enumerate(sources, 1):
            print(f"  {i}. {source}")
        
        print("\n✅ RAG system is working correctly!")
        print("\n🌐 To start the API server:")
        print("   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nMake sure:")
        print("1. Ollama is running (ollama serve)")
        print("2. Llama 3.2 model is available (ollama pull llama3.2:3b)")
        print("3. Example company is set up and documents are ingested")


if __name__ == "__main__":
    main()
