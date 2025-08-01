#!/usr/bin/env python3
"""
Demo script showing how each company has its own RAG knowledge base and custom prompts.
"""

import sys
import asyncio
from pathlib import Path

# Add app to path
sys.path.append(str(Path(__file__).parent.parent))

from app.core.rag_service import RAGService


async def demo_multi_company_rag():
    """Demonstrate multi-company RAG with different knowledge bases and prompts."""
    
    print("🤖 Multi-Company RAG Demo")
    print("=" * 80)
    print("This demo shows how each company gets:")
    print("  • Their own knowledge base (RAG)")
    print("  • Their own custom prompts/personas")
    print("  • Isolated, company-specific responses")
    print()
    
    # Test scenarios
    scenarios = [
        {
            "company": "Example Corporation",
            "rag_id": "example_company",
            "query": "What is your return policy?",
            "expectation": "Should reference Example Corp's return policy document"
        },
        {
            "company": "TechCorp Solutions", 
            "rag_id": "techcorp_solutions",
            "query": "What cloud services do you offer?",
            "expectation": "Should respond with technical details about cloud platform"
        },
        {
            "company": "Green Valley Healthcare",
            "rag_id": "green_valley_healthcare", 
            "query": "How do I schedule an appointment?",
            "expectation": "Should respond with empathy and healthcare-specific tone"
        },
        {
            "company": "Elite Legal Partners",
            "rag_id": "elite_legal_partners",
            "query": "What are your hourly rates?",
            "expectation": "Should respond professionally with legal disclaimer"
        }
    ]
    
    rag_service = RAGService()
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"🏢 Test {i}: {scenario['company']}")
        print(f"   RAG ID: {scenario['rag_id']}")
        print(f"   Query: \"{scenario['query']}\"")
        print(f"   Expected: {scenario['expectation']}")
        print()
        
        try:
            # Query the company's RAG system
            response, sources = rag_service.query_rag(
                rag_id=scenario['rag_id'],
                user_query=scenario['query'],
                max_chunks=3,
                temperature=0.2
            )
            
            print("📝 Response:")
            print("-" * 60)
            print(response)
            print("-" * 60)
            
            if sources:
                print(f"📚 Sources used ({len(sources)}):")
                for source in sources:
                    print(f"   • {source}")
            else:
                print("📚 No sources found (knowledge base may be empty)")
            
            print()
            
        except ValueError as e:
            print(f"❌ Error: {e}")
            print("   💡 This company's knowledge base may not be set up yet.")
            print(f"   💡 Run: python scripts/ingest_documents.py --rag-id \"{scenario['rag_id']}\" --docs-path \"data/{scenario['rag_id']}/\"")
            print()
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            print()
        
        if i < len(scenarios):
            print("⏳ Next test in 2 seconds...")
            await asyncio.sleep(2)
            print()
    
    print("=" * 80)
    print("🎯 Key Observations:")
    print()
    print("1. 🗃️  SEPARATE KNOWLEDGE BASES:")
    print("   Each company's RAG system only searches their own documents")
    print("   Example Corp can't see TechCorp's technical documentation")
    print("   Healthcare can't access legal firm's client information")
    print()
    print("2. 🎭 DIFFERENT PERSONAS:")
    print("   TechCorp: Technical and detailed responses")
    print("   Healthcare: Caring and empathetic tone")
    print("   Legal: Professional with disclaimers")
    print("   Example Corp: General business-friendly tone")
    print()
    print("3. 🔒 SECURITY ISOLATION:")
    print("   API keys ensure companies can only access their own data")
    print("   Cross-company information leakage is prevented")
    print("   Each tenant operates in complete isolation")
    print()
    print("4. ⚙️  CUSTOMIZABLE RETRIEVAL:")
    print("   Different chunk counts per company")
    print("   Company-specific similarity thresholds")
    print("   Tailored prompt templates")
    print()
    print("🚀 This demonstrates a true multi-tenant RAG system where:")
    print("   • Each company gets their own AI assistant")
    print("   • Responses are tailored to company brand and tone")
    print("   • Knowledge bases are completely isolated")
    print("   • Easy to scale to hundreds of companies")


if __name__ == "__main__":
    asyncio.run(demo_multi_company_rag())
