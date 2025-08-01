# Example Company ABC Documentation

This directory contains sample documents for ABC Corporation's knowledge base.

## Directory Structure

- `policies/` - Company policies and procedures
- `manuals/` - Product and user manuals  
- `faqs/` - Frequently asked questions

## Getting Started

1. Add your company documents to the appropriate subdirectories
2. Run the ingestion script:
   ```bash
   python scripts/ingest_documents.py --rag-id "company_abc" --docs-path "data/company_abc/"
   ```
3. Test the knowledge base:
   ```bash
   python scripts/test_query.py --rag-id "company_abc" --query "What is our return policy?"
   ```

## Supported File Types

- PDF (.pdf)
- Word documents (.docx, .doc)
- Text files (.txt, .md)

## Best Practices

- Use clear, descriptive filenames
- Keep documents up to date
- Organize by topic or department
- Include metadata in document headers when possible
