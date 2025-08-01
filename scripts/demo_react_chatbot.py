#!/usr/bin/env python3
"""
Demo script for the Multi-Company React RAG Chatbot
This script demonstrates the full workflow of the React-based chatbot system.
"""

import time
import requests
import asyncio
from datetime import datetime
from typing import Dict, List
import json

# Configuration
API_BASE_URL = "http://localhost:8000"
REACT_APP_URL = "http://localhost:3000"

class ReactChatbotDemo:
    def __init__(self):
        self.api_base = API_BASE_URL
        self.companies = [
            {
                "id": "example_company",
                "name": "Example Corporation",
                "api_key": "dev-key-change-in-production"
            },
            {
                "id": "techcorp_solutions",
                "name": "TechCorp Solutions",
                "api_key": "techcorp-api-key-2024"
            },
            {
                "id": "green_valley_healthcare",
                "name": "Green Valley Healthcare",
                "api_key": "healthcare-secure-key-456"
            },
            {
                "id": "elite_legal_partners",
                "name": "Elite Legal Partners",
                "api_key": "legal-partners-key-789"
            }
        ]

    def print_banner(self):
        """Print the demo banner."""
        print("\n" + "="*80)
        print("🚀 MULTI-COMPANY REACT RAG CHATBOT DEMO")
        print("="*80)
        print("🔥 Powered by:")
        print("   • React + TypeScript + Material-UI Frontend")
        print("   • FastAPI + Python Backend") 
        print("   • Ollama + Llama 3.2:3b")
        print("   • FAISS Vector Storage")
        print("   • Multi-Tenant Architecture")
        print("\n🌐 URLs:")
        print(f"   • API Server: {self.api_base}")
        print(f"   • React App: {REACT_APP_URL}")
        print("="*80)

    def check_servers(self) -> Dict[str, bool]:
        """Check if both API and React servers are running."""
        print("\n🔍 Checking server status...")
        
        # Check API server
        try:
            response = requests.get(f"{self.api_base}/health", timeout=5)
            api_status = response.status_code == 200
            print(f"   ✅ API Server: {'Running' if api_status else 'Not responding'}")
        except Exception as e:
            api_status = False
            print(f"   ❌ API Server: Not running ({str(e)})")

        # Check React server
        try:
            response = requests.get(REACT_APP_URL, timeout=5)
            react_status = response.status_code == 200
            print(f"   ✅ React App: {'Running' if react_status else 'Not responding'}")
        except Exception as e:
            react_status = False
            print(f"   ❌ React App: Not running ({str(e)})")

        return {"api": api_status, "react": react_status}

    def validate_company_access(self, company: Dict) -> bool:
        """Validate API access for a company."""
        try:
            headers = {"X-API-Key": company["api_key"]}
            response = requests.get(
                f"{self.api_base}/companies/{company['id']}/validate",
                headers=headers,
                timeout=10
            )
            return response.status_code == 200
        except Exception as e:
            print(f"   ❌ Error validating {company['name']}: {str(e)}")
            return False

    def test_chat_functionality(self, company: Dict, query: str) -> Dict:
        """Test chat functionality for a company."""
        try:
            headers = {"X-API-Key": company["api_key"]}
            payload = {"query": query}
            
            start_time = time.time()
            response = requests.post(
                f"{self.api_base}/chat/{company['id']}",
                headers=headers,
                json=payload,
                timeout=30
            )
            end_time = time.time()
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "success": True,
                    "answer": data["answer"],
                    "sources": data.get("sources", []),
                    "response_time": round(end_time - start_time, 2)
                }
            else:
                return {
                    "success": False,
                    "error": f"HTTP {response.status_code}: {response.text}"
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def demonstrate_company_personas(self):
        """Demonstrate different company personas."""
        print("\n🎭 COMPANY PERSONA DEMONSTRATION")
        print("-" * 50)
        
        test_queries = {
            "example_company": "What is your return policy?",
            "techcorp_solutions": "Tell me about your cloud platform services.",
            "green_valley_healthcare": "How do I schedule an appointment?",
            "elite_legal_partners": "What legal services do you offer?"
        }

        for company in self.companies:
            print(f"\n🏢 {company['name']}")
            print(f"   Company ID: {company['id']}")
            
            # Validate access
            is_valid = self.validate_company_access(company)
            if not is_valid:
                print("   ❌ Access validation failed")
                continue
            
            print("   ✅ Access validated")
            
            # Test chat
            query = test_queries.get(company['id'], "Hello, can you help me?")
            print(f"   🤖 Query: '{query}'")
            
            result = self.test_chat_functionality(company, query)
            
            if result["success"]:
                print(f"   ✅ Response time: {result['response_time']}s")
                print(f"   💬 Answer: {result['answer'][:100]}...")
                if result["sources"]:
                    print(f"   📄 Sources: {len(result['sources'])} documents")
            else:
                print(f"   ❌ Error: {result['error']}")

    def show_react_features(self):
        """Show React frontend features."""
        print("\n🎨 REACT FRONTEND FEATURES")
        print("-" * 50)
        features = [
            "🎨 Dynamic company theming with custom colors",
            "🔐 Real-time API key validation",
            "💬 Live chat interface with message history",
            "📱 Responsive Material-UI design",
            "🔄 Real-time message status indicators",
            "📄 Source document citations",
            "⚡ TypeScript for type safety",
            "🎭 Company-specific personas and branding",
            "📊 Multi-company support in single interface",
            "🚀 Live reload development experience"
        ]
        
        for feature in features:
            print(f"   {feature}")
            time.sleep(0.1)

    def show_usage_instructions(self):
        """Show usage instructions for the React app."""
        print("\n📖 HOW TO USE THE REACT CHATBOT")
        print("-" * 50)
        instructions = [
            f"1. 🌐 Open your browser to: {REACT_APP_URL}",
            "2. 🏢 Select a company from the dropdown",
            "3. 🔑 API key will auto-fill (or enter manually)",
            "4. 🔗 Click 'Connect' to validate access", 
            "5. 💬 Start chatting with the AI assistant",
            "6. 🎨 Notice the dynamic theming per company",
            "7. 📄 View source citations for answers",
            "8. 🔄 Switch companies to see different personas"
        ]
        
        for instruction in instructions:
            print(f"   {instruction}")
            time.sleep(0.2)

    def show_architecture_summary(self):
        """Show the system architecture."""
        print("\n🏗️ SYSTEM ARCHITECTURE")
        print("-" * 50)
        print("   Frontend (React + TypeScript):")
        print("   ├── 🎨 Material-UI components")
        print("   ├── 🏢 Company selection & validation")
        print("   ├── 💬 Real-time chat interface")
        print("   └── 🎭 Dynamic theming per company")
        print("")
        print("   Backend (FastAPI + Python):")
        print("   ├── 🔐 Multi-tenant authentication")
        print("   ├── 📊 Company-specific RAG configs")
        print("   ├── 🤖 Ollama integration")
        print("   └── 💾 FAISS vector storage")
        print("")
        print("   Data Isolation:")
        print("   ├── 🗂️ Separate vector stores per company")
        print("   ├── 🎭 Custom prompts per company")
        print("   ├── 🔑 Individual API keys")
        print("   └── 📄 Company-specific documents")

    async def run_demo(self):
        """Run the complete demo."""
        self.print_banner()
        
        # Check servers
        server_status = self.check_servers()
        
        if not server_status["api"]:
            print("\n❌ API server is not running!")
            print("   Please start it with: python -m uvicorn app.main:app --reload")
            return
            
        if not server_status["react"]:
            print("\n❌ React app is not running!")
            print("   Please start it with: cd frontend/company-chatbot && npm start")
            return

        # Show architecture
        self.show_architecture_summary()
        
        # Demonstrate personas
        self.demonstrate_company_personas()
        
        # Show React features
        self.show_react_features()
        
        # Show usage instructions
        self.show_usage_instructions()
        
        print("\n" + "="*80)
        print("🎉 DEMO COMPLETE!")
        print("✨ Your multi-company React RAG chatbot is ready!")
        print(f"🌐 Visit: {REACT_APP_URL}")
        print("="*80)

def main():
    """Main demo function."""
    demo = ReactChatbotDemo()
    asyncio.run(demo.run_demo())

if __name__ == "__main__":
    main()
