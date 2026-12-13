from pathlib import Path
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class ConfigRegistry(BaseSettings):

    # Database
    database_url: str

    # Directories
    upload_directory: Path = Path("uploads")
    model_directory: Path = Path("models")

    # LLM configuration
    ollama_base_url: str
    ollama_model: str

    # Embedding configuration
    embedding_model: str
    embedding_dimension: int

    # Vector database configuration
    qdrant_url: str
    qdrant_collection: str

    # RAG configuration
    chunk_size: int
    chunk_overlap: int
    top_k: int

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @classmethod
    @lru_cache(maxsize=1)
    def access(cls):
        return cls()