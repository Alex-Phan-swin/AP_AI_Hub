from pathlib import Path
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class ConfigRegistry(BaseSettings):

    # Existing database configuration
    database_url: str

    # Existing directories
    upload_directory: Path = Path("uploads")
    model_directory: Path = Path("models")

    # LLM configuration
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "qwen3:4b"

    # Embedding configuration
    embedding_model: str = "BAAI/bge-small-en-v1.5"
    embedding_dimension: int = 384

    # Vector database configuration
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "ai_hub_documents"

    # RAG configuration
    chunk_size: int = 400
    chunk_overlap: int = 60
    top_k: int = 5

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    @classmethod
    @lru_cache(maxsize=1)
    def access(cls):
        return cls()