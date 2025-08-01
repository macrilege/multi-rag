"""Application configuration management."""

import os
from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Ollama Configuration
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2:3b"
    ollama_embedding_model: str = "llama3.2:3b"
    
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_reload: bool = True
    
    # Storage Paths
    storage_root: Path = Path("./storage")
    configs_root: Path = Path("./configs")
    data_root: Path = Path("./data")
    
    # Logging
    log_level: str = "INFO"
    log_file: Optional[Path] = Path("./logs/app.log")
    
    # Security
    api_key_header: str = "X-API-Key"
    default_api_key: str = "dev-key-change-in-production"
    
    # RAG Configuration
    default_chunk_size: int = 1000
    default_chunk_overlap: int = 200
    default_max_chunks: int = 3
    default_temperature: float = 0.2
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    def __post_init__(self):
        """Create necessary directories on startup."""
        self.storage_root.mkdir(exist_ok=True)
        self.configs_root.mkdir(exist_ok=True)
        self.data_root.mkdir(exist_ok=True)
        if self.log_file:
            self.log_file.parent.mkdir(exist_ok=True)


# Global settings instance
settings = Settings()
