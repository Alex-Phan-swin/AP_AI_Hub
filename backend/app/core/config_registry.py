
from pathlib import Path
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class ConfigRegistry(BaseSettings):

    database_url: str = 'Add Later'

    upload_directory: Path = Path("uploads")

    model_directory: Path = Path("models")

    model_name: str = 'Add Later'

    model_path: Path = Path("models/<Name>")


    # Pydantic settings
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    @classmethod
    @lru_cache(maxsize=1)
    def access(cls):
        return cls()