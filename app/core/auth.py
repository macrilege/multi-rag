"""Enhanced authentication system for multi-tenant RAG API."""

import yaml
from typing import Dict, Optional, Set
from pathlib import Path
from fastapi import HTTPException, Header, Depends
from loguru import logger

from app.config import settings


class CompanyAuthManager:
    """Manages company-specific API keys and permissions."""
    
    def __init__(self):
        self.company_keys: Dict[str, str] = {}  # rag_id -> api_key
        self.key_to_company: Dict[str, str] = {}  # api_key -> rag_id
        self.load_company_keys()
    
    def load_company_keys(self):
        """Load company-specific API keys from configuration."""
        auth_config_path = settings.configs_root / "auth.yaml"
        
        if auth_config_path.exists():
            try:
                with open(auth_config_path, 'r', encoding='utf-8') as f:
                    auth_config = yaml.safe_load(f)
                
                companies = auth_config.get('companies', {})
                for rag_id, config in companies.items():
                    api_key = config.get('api_key')
                    if api_key:
                        self.company_keys[rag_id] = api_key
                        self.key_to_company[api_key] = rag_id
                
                logger.info(f"Loaded API keys for {len(self.company_keys)} companies")
                
            except Exception as e:
                logger.error(f"Error loading company auth config: {e}")
        else:
            logger.warning("No auth.yaml found, using default API key for all companies")
    
    def verify_company_access(self, api_key: str, rag_id: str) -> bool:
        """Verify if the API key has access to the specified RAG ID."""
        # If no company-specific keys are configured, use default key
        if not self.company_keys:
            return api_key == settings.default_api_key
        
        # Check if the API key is authorized for this company
        authorized_rag_id = self.key_to_company.get(api_key)
        if authorized_rag_id == rag_id:
            return True
        
        # Check if it's the master/default key (has access to all)
        if api_key == settings.default_api_key:
            return True
        
        return False
    
    def get_accessible_rag_ids(self, api_key: str) -> Set[str]:
        """Get all RAG IDs accessible with the given API key."""
        # Default key has access to all
        if api_key == settings.default_api_key:
            # Return all available RAG IDs
            from app.core.rag_service import RAGService
            rag_service = RAGService()
            return set(rag_service.list_available_rag_ids())
        
        # Company-specific key only has access to its own RAG ID
        authorized_rag_id = self.key_to_company.get(api_key)
        if authorized_rag_id:
            return {authorized_rag_id}
        
        return set()
    
    def get_company_name(self, rag_id: str) -> Optional[str]:
        """Get the company name for a RAG ID."""
        auth_config_path = settings.configs_root / "auth.yaml"
        
        if auth_config_path.exists():
            try:
                with open(auth_config_path, 'r', encoding='utf-8') as f:
                    auth_config = yaml.safe_load(f)
                
                company_config = auth_config.get('companies', {}).get(rag_id, {})
                return company_config.get('name', rag_id.replace('_', ' ').title())
            except:
                pass
        
        return rag_id.replace('_', ' ').title()


# Global auth manager instance
auth_manager = CompanyAuthManager()


async def verify_api_key_and_rag_access(
    rag_id: str,
    api_key: Optional[str] = Header(None, alias=settings.api_key_header)
) -> str:
    """Verify API key and check access to specific RAG ID."""
    if not api_key:
        raise HTTPException(
            status_code=401, 
            detail="API key required",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    if not auth_manager.verify_company_access(api_key, rag_id):
        raise HTTPException(
            status_code=403,
            detail=f"API key does not have access to RAG ID '{rag_id}'"
        )
    
    return api_key


async def verify_api_key_basic(
    api_key: Optional[str] = Header(None, alias=settings.api_key_header)
) -> str:
    """Basic API key verification without RAG ID check."""
    if not api_key:
        raise HTTPException(
            status_code=401,
            detail="API key required",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    # Check if it's a valid key (either default or company-specific)
    if api_key == settings.default_api_key or api_key in auth_manager.key_to_company:
        return api_key
    
    raise HTTPException(
        status_code=401,
        detail="Invalid API key"
    )
