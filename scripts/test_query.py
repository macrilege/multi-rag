#!/usr/bin/env python3
"""
Test script for querying RAG knowledge bases.

Usage:
    python scripts/test_query.py --rag-id "company_abc" --query "What is our return policy?"
    python scripts/test_query.py --rag-id "company_xyz" --query "Tell me about your products" --max-chunks 5
"""

import argparse
import sys
from pathlib import Path

# Add app to path
sys.path.append(str(Path(__file__).parent.parent))

from app.core.rag_service import RAGService


def main():
    parser = argparse.ArgumentParser(description="Test RAG query functionality")
    parser.add_argument("--rag-id", required=True, help="Company-specific RAG identifier")
    parser.add_argument("--query", required=True, help="Query to test")
    parser.add_argument("--max-chunks", type=int, default=None,
                       help="Maximum chunks to retrieve")
    parser.add_argument("--temperature", type=float, default=None,
                       help="LLM temperature (0.0-2.0)")
    
    args = parser.parse_args()
    
    try:
        rag_service = RAGService()
        
        print(f"RAG ID: {args.rag_id}")
        print(f"Query: {args.query}")
        print("-" * 50)
        
        response, sources = rag_service.query_rag(
            rag_id=args.rag_id,
            user_query=args.query,
            max_chunks=args.max_chunks,
            temperature=args.temperature
        )
        
        print("Response:")
        print(response)
        print("\n" + "-" * 50)
        print(f"Sources used ({len(sources)}):")
        for i, source in enumerate(sources, 1):
            print(f"  {i}. {source}")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
