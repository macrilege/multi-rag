#!/usr/bin/env python3
"""
Setup script for initializing a new company RAG configuration.

Usage:
    python scripts/setup_company.py --rag-id "company_abc" --name "ABC Corporation"
"""

import argparse
import sys
import yaml
from pathlib import Path

# Add app to path
sys.path.append(str(Path(__file__).parent.parent))

from app.config import settings


def create_company_config(rag_id: str, company_name: str, **kwargs):
    """Create a company-specific configuration file."""
    config = {
        "company_name": company_name,
        "brand_values": kwargs.get("brand_values", ["professionalism", "quality", "innovation"]),
        "persona": {
            "tone": kwargs.get("tone", "professional and friendly"),
            "style": kwargs.get("style", "clear and informative")
        },
        "retrieval": {
            "max_chunks": kwargs.get("max_chunks", 3),
            "similarity_threshold": kwargs.get("similarity_threshold", 0.7)
        }
    }
    
    config_path = settings.configs_root / f"{rag_id}.yaml"
    
    with open(config_path, 'w', encoding='utf-8') as f:
        yaml.dump(config, f, default_flow_style=False, sort_keys=False)
    
    return config_path


def create_data_directory(rag_id: str):
    """Create data directory structure for the company."""
    data_dir = settings.data_root / rag_id
    data_dir.mkdir(exist_ok=True)
    
    # Create subdirectories
    (data_dir / "policies").mkdir(exist_ok=True)
    (data_dir / "manuals").mkdir(exist_ok=True)
    (data_dir / "faqs").mkdir(exist_ok=True)
    
    # Create a README file
    readme_content = f"""# {rag_id.replace('_', ' ').title()} Document Collection

Place your company documents in the appropriate subdirectories:

- `policies/` - Company policies, terms of service, privacy policy
- `manuals/` - Product manuals, user guides, technical documentation
- `faqs/` - Frequently asked questions, help documents

Supported file formats:
- PDF (.pdf)
- Word documents (.docx, .doc)
- Text files (.txt, .md)

After adding documents, run the ingestion script:
```bash
python scripts/ingest_documents.py --rag-id "{rag_id}" --docs-path "data/{rag_id}/"
```
"""
    
    with open(data_dir / "README.md", 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    return data_dir


def main():
    parser = argparse.ArgumentParser(description="Setup new company RAG configuration")
    parser.add_argument("--rag-id", required=True, help="Company-specific RAG identifier")
    parser.add_argument("--name", required=True, help="Company display name")
    parser.add_argument("--brand-values", nargs="*", default=None,
                       help="Company brand values (space-separated)")
    parser.add_argument("--tone", default="professional and friendly",
                       help="Company communication tone")
    parser.add_argument("--style", default="clear and informative",
                       help="Company communication style")
    parser.add_argument("--max-chunks", type=int, default=3,
                       help="Maximum chunks to retrieve for this company")
    
    args = parser.parse_args()
    
    try:
        # Create configuration file
        config_path = create_company_config(
            rag_id=args.rag_id,
            company_name=args.name,
            brand_values=args.brand_values,
            tone=args.tone,
            style=args.style,
            max_chunks=args.max_chunks
        )
        
        # Create data directory structure
        data_dir = create_data_directory(args.rag_id)
        
        print(f"Company setup completed for: {args.name}")
        print(f"RAG ID: {args.rag_id}")
        print(f"Configuration saved to: {config_path}")
        print(f"Data directory created at: {data_dir}")
        print("\nNext steps:")
        print(f"1. Add documents to: data/{args.rag_id}/")
        print(f"2. Run ingestion: python scripts/ingest_documents.py --rag-id \"{args.rag_id}\" --docs-path \"data/{args.rag_id}/\"")
        print(f"3. Test queries: python scripts/test_query.py --rag-id \"{args.rag_id}\" --query \"Your test question\"")
        
    except Exception as e:
        print(f"Error during setup: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
