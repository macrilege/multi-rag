"""Tests for RAG service functionality."""

import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, patch

from app.core.rag_service import RAGService
from app.models import CompanyConfig


@pytest.fixture
def temp_storage():
    """Create temporary storage directory for tests."""
    temp_dir = tempfile.mkdtemp()
    yield Path(temp_dir)
    shutil.rmtree(temp_dir)


@pytest.fixture
def sample_company_config():
    """Sample company configuration for testing."""
    return CompanyConfig(
        company_name="Test Company",
        brand_values=["quality", "innovation"],
        persona={"tone": "professional", "style": "helpful"},
        retrieval={"max_chunks": 3, "similarity_threshold": 0.7}
    )


@pytest.fixture
def rag_service():
    """RAG service instance for testing."""
    with patch('app.core.rag_service.OllamaEmbeddings'), \
         patch('app.core.rag_service.ChatOllama'):
        return RAGService()


def test_get_document_loader_pdf(rag_service):
    """Test PDF document loader selection."""
    loader = rag_service.get_document_loader("test.pdf")
    assert loader is not None


def test_get_document_loader_unsupported(rag_service):
    """Test unsupported file type handling."""
    with pytest.raises(ValueError, match="Unsupported file type"):
        rag_service.get_document_loader("test.xyz")


def test_build_prompt_template(rag_service, sample_company_config):
    """Test prompt template building."""
    template = rag_service._build_prompt_template(sample_company_config)
    assert "Test Company" in template
    assert "{context}" in template
    assert "{question}" in template


@patch('app.core.rag_service.settings')
def test_list_available_rag_ids(mock_settings, rag_service, temp_storage):
    """Test listing available RAG IDs."""
    mock_settings.storage_root = temp_storage
    
    # Create mock FAISS index directories
    (temp_storage / "faiss_index_company1").mkdir()
    (temp_storage / "faiss_index_company2").mkdir()
    (temp_storage / "other_dir").mkdir()
    
    rag_ids = rag_service.list_available_rag_ids()
    assert "company1" in rag_ids
    assert "company2" in rag_ids
    assert len(rag_ids) == 2


def test_company_config_defaults(rag_service):
    """Test default company configuration generation."""
    with patch('app.core.rag_service.settings'):
        config = rag_service.get_company_config("test_company")
        assert config.company_name == "Test Company"
        assert "professionalism" in config.brand_values
