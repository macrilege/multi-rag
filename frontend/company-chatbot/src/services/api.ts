import axios from 'axios';
import { Company, ChatResponse, CompanyConfig } from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// Configure axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Companies data (in production, this would come from an API)
export const COMPANIES: Company[] = [
  {
    id: 'example_company',
    name: 'Example Corporation',
    description: 'Demo company for testing RAG chatbot',
    contact_email: 'demo@example.com',
    api_key: 'dev-key-change-in-production'
  },
  {
    id: 'techcorp_solutions',
    name: 'TechCorp Solutions',
    description: 'Technology solutions provider',
    contact_email: 'contact@techcorp.com',
    api_key: 'techcorp-api-key-2024'
  },
  {
    id: 'green_valley_healthcare',
    name: 'Green Valley Healthcare',
    description: 'Healthcare services provider',
    contact_email: 'info@greenvalley.com',
    api_key: 'healthcare-secure-key-456'
  },
  {
    id: 'elite_legal_partners',
    name: 'Elite Legal Partners',
    description: 'Legal services firm',
    contact_email: 'partners@elitelegal.com',
    api_key: 'legal-partners-key-789'
  }
];

export const getCompanyById = (id: string): Company | undefined => {
  return COMPANIES.find(company => company.id === id);
};

export const validateApiKey = async (companyId: string, apiKey: string): Promise<boolean> => {
  try {
    // Use the /rag-ids endpoint to validate API key and check access to the company
    const response = await api.get('/rag-ids', {
      headers: {
        'X-API-Key': apiKey
      }
    });

    // Check if the response includes the requested company
    const companies = response.data.companies || [];
    return companies.some((company: any) => company.rag_id === companyId);
  } catch (error) {
    console.error('API key validation failed:', error);
    return false;
  }
};

export const getCompanyConfig = async (companyId: string, apiKey: string): Promise<CompanyConfig> => {
  // Since there's no specific config endpoint, return basic info from the companies list
  const response = await api.get('/rag-ids', {
    headers: {
      'X-API-Key': apiKey
    }
  });

  // Find the company in the response
  const company = response.data.companies?.find((c: any) => c.rag_id === companyId);
  if (company) {
    return {
      name: company.company_name,
      rag_id: company.rag_id,
      description: company.description || 'Company chatbot powered by RAG',
      embedding_model: company.embedding_model || 'nomic-embed-text:latest',
      llm_model: company.llm_model || 'llama3.2:latest'
    };
  }

  throw new Error(`Company config not found for ${companyId}`);
};

export const sendChatMessage = async (
  message: string,
  companyId: string,
  apiKey: string
): Promise<ChatResponse> => {
  try {
    const response = await api.post('/chat', {
      query: message,
      rag_id: companyId
    }, {
      headers: {
        'X-API-Key': apiKey
      }
    });

    return {
      response: response.data.response,
      rag_id: response.data.rag_id,
      chunks_used: response.data.chunks_used,
      sources: response.data.sources
    };
  } catch (error) {
    console.error('Chat message failed:', error);
    throw new Error('Failed to send chat message. Please try again.');
  }
};
