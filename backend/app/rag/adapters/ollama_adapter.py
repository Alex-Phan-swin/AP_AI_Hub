import httpx

from app.core.config_registry import ConfigRegistry
from app.rag.interfaces.llm_client import LLMClient


class OllamaAdapter(LLMClient):

    def __init__(self):

        config = ConfigRegistry.access()

        self.base_url = config.ollama_base_url
        self.model = config.ollama_model


    def generate(self, prompt: str) -> str:

        response = httpx.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.2
                }
            },
            timeout=180.0
        )

        response.raise_for_status()

        result = response.json()

        return result["response"].strip()