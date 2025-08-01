import React, { useState } from 'react';
import { Company } from '../types';
import { COMPANIES, validateApiKey } from '../services/api';

interface CompanySelectorProps {
  selectedCompany: Company | null;
  onCompanySelect: (company: Company, apiKey: string) => void;
}

const CompanySelector: React.FC<CompanySelectorProps> = ({
  selectedCompany,
  onCompanySelect,
}) => {
  const [companyId, setCompanyId] = useState<string>('');
  const [apiKey, setApiKey] = useState<string>('');
  const [validationStatus, setValidationStatus] = useState<'idle' | 'validating' | 'success' | 'error'>('idle');
  const [errorMessage, setErrorMessage] = useState<string>('');
  const [isValidating, setIsValidating] = useState<boolean>(false);

  // Auto-fill test API key when company is selected
  const handleCompanyChange = (newCompanyId: string) => {
    setCompanyId(newCompanyId);
    setValidationStatus('idle');
    setErrorMessage('');
    
    // Auto-fill the test API key for the selected company
    if (newCompanyId) {
      const company = COMPANIES.find(c => c.id === newCompanyId);
      if (company) {
        setApiKey(company.api_key);
      }
    } else {
      setApiKey('');
    }
  };

  const handleConnect = async () => {
    if (!companyId || !apiKey) return;

    setIsValidating(true);
    setValidationStatus('validating');
    setErrorMessage('');

    try {
      // Check if this is a test API key (for demo purposes)
      const company = COMPANIES.find(c => c.id === companyId);
      const isTestKey = company && apiKey === company.api_key;
      
      if (isTestKey) {
        // For test keys, simulate successful validation
        setValidationStatus('success');
        onCompanySelect(company, apiKey);
      } else {
        // For custom keys, validate with backend
        const isValid = await validateApiKey(companyId, apiKey);
        if (isValid) {
          if (company) {
            setValidationStatus('success');
            onCompanySelect(company, apiKey);
          }
        } else {
          setValidationStatus('error');
          setErrorMessage('Invalid API key for this company');
        }
      }
    } catch (error) {
      setValidationStatus('error');
      setErrorMessage('Failed to validate API key. Please try again.');
      console.error('API validation error:', error);
    } finally {
      setIsValidating(false);
    }
  };

  const getStatusIcon = () => {
    switch (validationStatus) {
      case 'validating':
        return (
          <svg className="animate-spin h-5 w-5 text-blue-500" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
          </svg>
        );
      case 'success':
        return (
          <svg className="h-5 w-5 text-green-500" fill="currentColor" viewBox="0 0 20 20">
            <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
          </svg>
        );
      case 'error':
        return (
          <svg className="h-5 w-5 text-red-500" fill="currentColor" viewBox="0 0 20 20">
            <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
          </svg>
        );
      default:
        return null;
    }
  };

  const getCompanyColor = () => {
    if (!companyId) return 'bg-blue-600 hover:bg-blue-700';
    
    switch (companyId) {
      case 'techcorp_solutions':
        return 'bg-blue-600 hover:bg-blue-700';
      case 'green_valley_healthcare':
        return 'bg-green-600 hover:bg-green-700';
      case 'elite_legal_partners':
        return 'bg-orange-600 hover:bg-orange-700';
      default:
        return 'bg-blue-600 hover:bg-blue-700';
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-lg p-6 mb-8">
      <div className="flex items-center gap-3 mb-6">
        <svg className="w-6 h-6 text-blue-600" fill="currentColor" viewBox="0 0 20 20">
          <path fillRule="evenodd" d="M4 4a2 2 0 012-2h8a2 2 0 012 2v12a1 1 0 110 2h-3a1 1 0 01-1-1v-6a1 1 0 00-1-1H9a1 1 0 00-1 1v6a1 1 0 01-1 1H4a1 1 0 110-2V4zm3 1h2v2H7V5zm2 4H7v2h2V9zm2-4h2v2h-2V5zm2 4h-2v2h2V9z" clipRule="evenodd" />
        </svg>
        <h2 className="text-2xl font-bold text-gray-800">Company Connection</h2>
      </div>

      {/* Test Keys Information */}
      <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-6">
        <div className="flex items-start gap-3">
          <svg className="w-5 h-5 text-blue-600 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
            <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clipRule="evenodd" />
          </svg>
          <div>
            <h3 className="text-sm font-semibold text-blue-800 mb-1">Test Mode</h3>
            <p className="text-sm text-blue-700">
              Test API keys are automatically loaded when you select a company. These keys connect to demo data for testing the RAG chatbot functionality.
            </p>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Company Selection */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Company
          </label>
          <select
            value={companyId}
            onChange={(e) => handleCompanyChange(e.target.value)}
            disabled={isValidating}
            className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 disabled:bg-gray-100 disabled:cursor-not-allowed"
          >
            <option value="">Select a company...</option>
            {COMPANIES.map((company) => (
              <option key={company.id} value={company.id}>
                {company.name} - {company.description}
              </option>
            ))}
          </select>
        </div>

        {/* API Key Input */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            API Key
            {companyId && (
              <span className="ml-2 text-xs text-green-600 font-normal">
                (Test key auto-filled)
              </span>
            )}
          </label>
          <div className="relative">
            <input
              type="text"
              value={apiKey}
              onChange={(e) => setApiKey(e.target.value)}
              disabled={isValidating}
              placeholder={companyId ? "Test API key loaded" : "Enter your company API key"}
              className="w-full px-3 py-2 pr-10 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 disabled:bg-gray-100 disabled:cursor-not-allowed"
            />
            {getStatusIcon() && (
              <div className="absolute inset-y-0 right-0 pr-3 flex items-center">
                {getStatusIcon()}
              </div>
            )}
          </div>
          <p className="mt-1 text-sm text-gray-500">
            {validationStatus === 'success' 
              ? 'Connected successfully' 
              : validationStatus === 'error'
              ? errorMessage
              : companyId 
              ? 'Test API key ready for connection'
              : 'Select a company to auto-fill test API key'
            }
          </p>
        </div>
      </div>

      {/* Error Message */}
      {errorMessage && validationStatus === 'error' && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
          <div className="flex items-center">
            <svg className="w-5 h-5 text-red-500 mr-2" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
            </svg>
            <span className="text-red-700 text-sm">{errorMessage}</span>
          </div>
        </div>
      )}

      {/* Connect Button */}
      <div className="mt-6">
        <button
          onClick={handleConnect}
          disabled={!companyId || !apiKey || isValidating}
          className={`w-full px-4 py-2 text-white font-medium rounded-lg transition-colors disabled:bg-gray-300 disabled:cursor-not-allowed ${getCompanyColor()}`}
        >
          {isValidating || validationStatus === 'validating' ? 'Connecting...' : 'Connect'}
        </button>
      </div>

      {/* Selected Company Info */}
      {selectedCompany && (
        <div className="mt-6 p-4 bg-green-50 border border-green-200 rounded-lg">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 rounded-full bg-green-600 flex items-center justify-center text-white font-bold">
                {selectedCompany.name.charAt(0)}
              </div>
              <div>
                <h3 className="font-semibold text-green-800">{selectedCompany.name}</h3>
                <p className="text-sm text-green-600">{selectedCompany.description}</p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                Connected
              </span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default CompanySelector;
