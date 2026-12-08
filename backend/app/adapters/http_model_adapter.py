import httpx
from pathlib import Path

from app.adapters.model_inference_client import ModelInferenceClient
from app.core.config_registry import ConfigRegistry


class HttpModelAdapter(ModelInferenceClient):

    def __init__(self):

        config = ConfigRegistry.access()

        self.base_url = config.model_service_url
        self.model_name = config.model_name

    async def access(self, image_path: str, prompt: str) -> dict:

        image = Path(image_path)

        async with httpx.AsyncClient(timeout=120) as client:

            response = await client.post(
                f"{self.base_url.rstrip('/')}/api/generate",
                json={
                    "model": self.model_name,
                    "prompt": prompt,
                    "images": [
                        __import__("base64").b64encode(
                            image.read_bytes()
                        ).decode("utf-8")
                    ],
                    "stream": False
                }
            )

            response.raise_for_status()

            result = response.json()

        return {
            "analysis": result.get("response", "")
        }