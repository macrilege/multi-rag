# Multi-Tenant RAG Architecture Guide

## Overview
This RAG system implements true multi-tenancy where each company gets:
- **Isolated knowledge base** (their own vector store)
- **Custom company persona** (tailored prompts and tone)
- **Secure API access** (company-specific API keys)
- **Branded responses** (company values and style)

## Architecture Components

### 1. Knowledge Base Isolation
```
storage/
├── faiss_index_example_company/     # Example Corp's documents
├── faiss_index_techcorp_solutions/  # TechCorp's technical docs  
├── faiss_index_green_valley_healthcare/  # Healthcare patient info
└── faiss_index_elite_legal_partners/     # Legal services info
```

### 2. Company Configuration System
```
configs/
├── example_company.yaml           # Example Corp's persona
├── techcorp_solutions.yaml       # Technical, detailed responses
├── green_valley_healthcare.yaml  # Caring, empathetic tone
├── elite_legal_partners.yaml     # Professional, legal disclaimers
└── auth.yaml                      # API keys per company
```

### 3. API Security Layer
```yaml
# auth.yaml
companies:
  techcorp_solutions:
    api_key: "techcorp-api-key-2024"
  green_valley_healthcare:
    api_key: "healthcare-secure-key-456"
  # Each company gets unique API key
```

## Company Examples

### TechCorp Solutions (Technical Company)
**Persona**: Technical and professional
**Style**: Detailed and precise
**Knowledge**: Cloud services, enterprise solutions, technical support
**Prompt**: Emphasizes technical excellence, security, scalability

```yaml
# techcorp_solutions.yaml
company_name: "TechCorp Solutions"
persona:
  tone: "technical and professional"
  style: "detailed and precise"
prompt_template: |
  You are TechCorp Solutions' AI technical assistant...
  - Emphasize technical capabilities
  - Provide detailed implementation guidance
  - Reference 24/7 support and training programs
```

### Green Valley Healthcare (Healthcare Provider)
**Persona**: Caring and empathetic
**Style**: Clear and reassuring  
**Knowledge**: Patient services, appointments, insurance, medical procedures
**Prompt**: Prioritizes patient care, includes medical disclaimers

```yaml
# green_valley_healthcare.yaml
company_name: "Green Valley Healthcare"
persona:
  tone: "caring and empathetic"
  style: "clear and reassuring"
prompt_template: |
  You are Green Valley Healthcare's patient support AI...
  - Show empathy and understanding
  - Never provide medical diagnosis
  - Direct to healthcare providers for medical concerns
```

### Elite Legal Partners (Law Firm)
**Persona**: Professional and authoritative
**Style**: Precise and thorough
**Knowledge**: Legal services, consultation process, fees, legal procedures
**Prompt**: Includes legal disclaimers, emphasizes confidentiality

```yaml
# elite_legal_partners.yaml  
company_name: "Elite Legal Partners"
persona:
  tone: "professional and authoritative" 
  style: "precise and thorough"
prompt_template: |
  You are Elite Legal Partners' client services AI...
  - Never provide specific legal advice
  - Recommend consultation with attorneys
  - Emphasize confidentiality and privilege
```

## Data Flow

### 1. Document Ingestion (Per Company)
```bash
# Each company ingests their own documents
python scripts/ingest_documents.py --rag-id "techcorp_solutions" --docs-path "data/techcorp_solutions/"
python scripts/ingest_documents.py --rag-id "green_valley_healthcare" --docs-path "data/green_valley_healthcare/"
```

### 2. Query Processing
```
User Query → API Key Validation → RAG ID Authorization → Company Config Loading → 
Vector Search (Company's FAISS index) → Custom Prompt Template → LLM Generation → Response
```

### 3. Response Generation
1. **Load company config**: Get persona, tone, custom instructions
2. **Search company docs**: Only search that company's vector store
3. **Apply company prompt**: Use custom template with company branding
4. **Generate response**: LLM responds in company's voice and style

## API Usage Examples

### TechCorp Query (Technical Response)
```bash
curl -X POST http://localhost:8000/chat \
  -H "X-API-Key: techcorp-api-key-2024" \
  -d '{"rag_id": "techcorp_solutions", "query": "What cloud services do you offer?"}'

# Response: Technical details about IaaS, PaaS, SaaS with enterprise focus
```

### Healthcare Query (Empathetic Response)  
```bash
curl -X POST http://localhost:8000/chat \
  -H "X-API-Key: healthcare-secure-key-456" \
  -d '{"rag_id": "green_valley_healthcare", "query": "How do I schedule an appointment?"}'

# Response: Caring tone with multiple scheduling options, patient-focused
```

### Legal Query (Professional with Disclaimers)
```bash
curl -X POST http://localhost:8000/chat \
  -H "X-API-Key: legal-partners-key-789" \
  -d '{"rag_id": "elite_legal_partners", "query": "What are your hourly rates?"}'

# Response: Professional tone with fee structure and legal disclaimers
```

## Security Features

### 1. API Key Isolation
- Each company has unique API key
- Keys only grant access to assigned RAG ID
- Cross-company access attempts are blocked
- Master key available for admin access

### 2. Data Isolation
- Vector stores are completely separate
- No cross-contamination of company data
- Each company only searches their own documents
- Storage directories are isolated by RAG ID

### 3. Configuration Security
- Company configs stored separately
- API keys in secure auth.yaml
- Rate limiting per company
- Audit logging for all access

## Scaling Considerations

### Adding New Companies
1. Create company configuration file
2. Add API key to auth.yaml
3. Create data directory structure
4. Ingest company documents
5. Test with company-specific queries

### Performance Optimization
- **Vector Store Caching**: Keep frequently accessed stores in memory
- **Parallel Processing**: Handle multiple companies simultaneously  
- **Load Balancing**: Distribute companies across multiple servers
- **Batch Ingestion**: Process multiple documents efficiently

### Deployment Strategies
- **Single Server**: All companies on one Mac Mini (small scale)
- **Company Sharding**: Group companies by server
- **Kubernetes**: Container orchestration for large scale
- **Edge Deployment**: Regional servers for global companies

## Benefits

### For Service Providers
- **Scalable**: Add unlimited companies without code changes
- **Secure**: Complete data isolation between tenants
- **Customizable**: Each company gets branded experience
- **Profitable**: One system serves many clients

### For Companies/Clients  
- **Branded**: AI responds in their company voice
- **Secure**: Their data never mixes with competitors
- **Tailored**: Responses match their industry and style
- **Controlled**: Only their API key accesses their data

This architecture enables true Software-as-a-Service (SaaS) for RAG systems, where one deployment can serve hundreds of companies with complete isolation and customization.
