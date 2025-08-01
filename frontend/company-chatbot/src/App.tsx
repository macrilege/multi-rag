import React, { useState } from 'react';
import CompanySelector from './components/CompanySelector';
import ChatInterface from './components/ChatInterface';
import { Company } from './types';

function App() {
  const [selectedCompany, setSelectedCompany] = useState<Company | null>(null);
  const [apiKey, setApiKey] = useState<string>('');

  const handleCompanySelect = (company: Company, key: string) => {
    setSelectedCompany(company);
    setApiKey(key);
  };

  const getCompanyTheme = () => {
    if (!selectedCompany) return 'bg-gradient-to-br from-blue-50 to-indigo-100';
    
    switch (selectedCompany.id) {
      case 'techcorp_solutions':
        return 'bg-gradient-to-br from-blue-50 to-blue-100';
      case 'green_valley_healthcare':
        return 'bg-gradient-to-br from-green-50 to-emerald-100';
      case 'elite_legal_partners':
        return 'bg-gradient-to-br from-orange-50 to-amber-100';
      default:
        return 'bg-gradient-to-br from-blue-50 to-indigo-100';
    }
  };

  const getHeaderTheme = () => {
    if (!selectedCompany) return 'bg-gradient-to-r from-blue-600 to-indigo-600';
    
    switch (selectedCompany.id) {
      case 'techcorp_solutions':
        return 'bg-gradient-to-r from-blue-600 to-blue-700';
      case 'green_valley_healthcare':
        return 'bg-gradient-to-r from-green-600 to-emerald-600';
      case 'elite_legal_partners':
        return 'bg-gradient-to-r from-orange-600 to-amber-600';
      default:
        return 'bg-gradient-to-r from-blue-600 to-indigo-600';
    }
  };

  return (
    <div className={`min-h-screen ${getCompanyTheme()} py-8`}>
      <div className="max-w-6xl mx-auto px-4">
        {/* Header */}
        <div className={`${getHeaderTheme()} rounded-lg shadow-lg p-8 mb-8 text-white text-center`}>
          <div className="flex justify-center items-center gap-4 mb-4">
            <svg className="w-10 h-10" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M4 4a2 2 0 012-2h8a2 2 0 012 2v12a1 1 0 110 2h-3a1 1 0 01-1-1v-6a1 1 0 00-1-1H9a1 1 0 00-1 1v6a1 1 0 01-1 1H4a1 1 0 110-2V4zm3 1h2v2H7V5zm2 4H7v2h2V9zm2-4h2v2h-2V5zm2 4h-2v2h2V9z" clipRule="evenodd" />
            </svg>
            <h1 className="text-4xl font-bold">
              Multi-Company RAG Chatbot
            </h1>
            <svg className="w-10 h-10" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M18 10c0 3.866-3.582 7-8 7a8.841 8.841 0 01-4.083-.98L2 17l1.338-3.123C2.493 12.767 2 11.434 2 10c0-3.866 3.582-7 8-7s8 3.134 8 7zM7 9H5v2h2V9zm8 0h-2v2h2V9zM9 9h2v2H9V9z" clipRule="evenodd" />
            </svg>
          </div>
          <h2 className="text-xl font-semibold opacity-90 mb-2">
            Intelligent AI Assistant powered by Ollama & Llama 3.2
          </h2>
          <p className="opacity-80">
            Connect to your company's knowledge base and start chatting
          </p>
        </div>

        {/* Company Selector */}
        <CompanySelector
          selectedCompany={selectedCompany}
          onCompanySelect={handleCompanySelect}
        />

        {/* Chat Interface */}
        {selectedCompany && apiKey && (
          <div className="mt-8 transition-all duration-500 ease-in-out">
            <div className="bg-white rounded-lg shadow-lg overflow-hidden">
              <ChatInterface company={selectedCompany} apiKey={apiKey} />
            </div>
          </div>
        )}

        {/* Info Section */}
        {!selectedCompany && (
          <div className="bg-white rounded-lg shadow-lg p-8 text-center mt-8">
            <h3 className="text-2xl font-semibold text-gray-800 mb-4">
              Welcome to the Multi-Company RAG System
            </h3>
            <p className="text-gray-600 mb-4 max-w-3xl mx-auto">
              This system demonstrates how different companies can have their own isolated
              knowledge bases and custom AI personalities powered by Retrieval-Augmented Generation (RAG).
            </p>
            <p className="text-gray-500 text-sm">
              Select a company above to start chatting with their AI assistant.
              Each company has its own documents, configurations, and persona.
            </p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
