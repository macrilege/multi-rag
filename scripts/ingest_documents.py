#!/usr/bin/env python3
"""
Document ingestion script for RAG knowledge bases.

Usage:
    python scripts/ingest_documents.py --rag-id "company_abc" --docs-path "data/company_abc/"
    python scripts/ingest_documents.py --rag-id "company_xyz" --docs-path "data/company_xyz/manual.pdf" "data/company_xyz/faq.pdf"
"""

import argparse
import sys
from pathlib import Path
from typing import List

# Add app to path
sys.path.append(str(Path(__file__).parent.parent))

from app.core.rag_service import RAGService
from app.config import settings


def collect_documents(paths: List[str]) -> List[str]:
    """Collect all document files from given paths."""
    documents = []
    supported_extensions = {'.pdf', '.docx', '.doc', '.txt', '.md'}
    
    for path_str in paths:
        path = Path(path_str)
        
        if path.is_file():
            if path.suffix.lower() in supported_extensions:
                documents.append(str(path.absolute()))
            else:
                print(f"Warning: Skipping unsupported file type: {path}")
        elif path.is_dir():
            for ext in supported_extensions:
                documents.extend([str(p.absolute()) for p in path.rglob(f"*{ext}")])
        else:
            print(f"Warning: Path not found: {path}")
    
    return documents


def main():
    parser = argparse.ArgumentParser(description="Ingest documents into RAG knowledge base")
    parser.add_argument("--rag-id", required=True, help="Company-specific RAG identifier")
    parser.add_argument("--docs-path", nargs="+", required=True, 
                       help="Document file paths or directories")
    parser.add_argument("--chunk-size", type=int, default=None,
                       help="Text chunk size (default: from config)")
    parser.add_argument("--chunk-overlap", type=int, default=None,
                       help="Text chunk overlap (default: from config)")
    
    args = parser.parse_args()
    
    # Collect all document files
    document_paths = collect_documents(args.docs_path)
    
    if not document_paths:
        print("Error: No valid documents found!")
        sys.exit(1)
    
    print(f"Found {len(document_paths)} documents to process:")
    for doc in document_paths:
        print(f"  - {doc}")
    
    # Initialize RAG service and ingest documents
    try:
        rag_service = RAGService()
        
        print(f"\nIngesting documents for RAG ID: {args.rag_id}")
        documents_processed, chunks_created = rag_service.ingest_documents(
            rag_id=args.rag_id,
            document_paths=document_paths,
            chunk_size=args.chunk_size,
            chunk_overlap=args.chunk_overlap
        )
        
        print(f"\nIngestion completed successfully!")
        print(f"Documents processed: {documents_processed}")
        print(f"Chunks created: {chunks_created}")
        print(f"Knowledge base saved for RAG ID: {args.rag_id}")
        
    except Exception as e:
        print(f"Error during ingestion: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
