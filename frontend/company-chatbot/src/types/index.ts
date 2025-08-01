// Type definitions for the company chatbot

export interface Company {
  id: string;
  name: string;
  description: string;
  contact_email: string;
  api_key: string;
  theme?: CompanyTheme;
}

export interface CompanyTheme {
  primaryColor: string;
  secondaryColor: string;
  logoUrl?: string;
  backgroundColor: string;
  textColor: string;
  accentColor: string;
}

export interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
  sources?: DocumentSource[];
}

export interface ChatMessage {
  id: string;
  content: string;
  sender: 'user' | 'assistant';
  timestamp: Date;
  sources?: DocumentSource[];
}

export interface DocumentSource {
  filename: string;
  content: string;
  score: number;
}

export interface ChatResponse {
  response: string;
  rag_id: string;
  chunks_used: number;
  sources?: string[];
}

export interface ApiError {
  detail: string;
}

export interface CompanyConfig {
  rag_id: string;
  name: string;
  description: string;
  embedding_model: string;
  llm_model: string;
  prompt_template?: string;
}
