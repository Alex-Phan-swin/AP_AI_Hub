from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.core.config_registry import ConfigRegistry


class MediaRepository:

    def __init__(self):

        config = ConfigRegistry.access()

        self.upload_directory = config.upload_directory

        self.upload_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    async def save(self, asset: UploadFile):

        extension = Path(asset.filename or "").suffix.lower()

        allowed_extensions = {
            ".png", ".jpg", ".jpeg", ".webp",
            ".pdf", ".txt", ".docx"
        }

        if extension not in allowed_extensions:
            raise ValueError("Unsupported file type")

        filename = f"{uuid4().hex}{extension}"

        file_path = self.upload_directory / filename

        with file_path.open("wb") as file:
            while chunk := await asset.read(1024 * 1024):
                file.write(chunk)

        return file_path

    def get(self, filename: str):

        file_path = self.upload_directory / filename

        if not file_path.is_file() or file_path.parent.resolve() != self.upload_directory.resolve():
            return None

        return file_path