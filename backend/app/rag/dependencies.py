from functools import lru_cache

from app.rag.services.embedding_service import EmbeddingService
from app.rag.repositories.vector_repository import VectorRepository
from app.rag.adapters.ollama_adapter import OllamaAdapter


@lru_cache(maxsize=1)
def get_embedding_service():

    return EmbeddingService()


@lru_cache(maxsize=1)
def get_vector_repository():

    return VectorRepository()


@lru_cache(maxsize=1)
def get_llm_client():

    return OllamaAdapter()