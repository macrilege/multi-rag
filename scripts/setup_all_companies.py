#!/usr/bin/env python3
"""
Setup script for multiple companies with their specific configurations.
Creates all company RAG configurations and data directories.
"""

import sys
from pathlib import Path

# Add app to path
sys.path.append(str(Path(__file__).parent.parent))

from scripts.setup_company import create_company_config, create_data_directory

def setup_all_companies():
    """Setup all demo companies with their configurations."""
    
    companies = [
        {
            "rag_id": "techcorp_solutions",
            "name": "TechCorp Solutions", 
            "brand_values": ["innovation", "cutting-edge technology", "customer success", "reliability"],
            "tone": "technical and professional",
            "style": "detailed and precise",
            "max_chunks": 5
        },
        {
            "rag_id": "green_valley_healthcare",
            "name": "Green Valley Healthcare",
            "brand_values": ["compassionate care", "patient-first approach", "medical excellence", "community health"],
            "tone": "caring and empathetic", 
            "style": "clear and reassuring",
            "max_chunks": 4
        },
        {
            "rag_id": "elite_legal_partners",
            "name": "Elite Legal Partners",
            "brand_values": ["legal excellence", "client advocacy", "ethical practice", "professional integrity"],
            "tone": "professional and authoritative",
            "style": "precise and thorough",
            "max_chunks": 6
        }
    ]
    
    print("🏢 Setting up multi-company RAG configurations...")
    print("=" * 60)
    
    for company in companies:
        print(f"\n📋 Setting up: {company['name']}")
        
        try:
            # Create configuration
            config_path = create_company_config(**company)
            print(f"   ✅ Configuration: {config_path}")
            
            # Create data directory
            data_dir = create_data_directory(company["rag_id"])
            print(f"   📁 Data directory: {data_dir}")
            
        except Exception as e:
            print(f"   ❌ Error setting up {company['name']}: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 Multi-company setup completed!")
    print("\nNext steps:")
    print("1. Add documents to each company's data directory")
    print("2. Run ingestion for each company:")
    for company in companies:
        rag_id = company["rag_id"]
        print(f"   python scripts/ingest_documents.py --rag-id \"{rag_id}\" --docs-path \"data/{rag_id}/\"")
    print("3. Test with the multi-company API test script")


if __name__ == "__main__":
    setup_all_companies()
