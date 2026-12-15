import httpx
import logging
import re
import time

from app.core.config_registry import ConfigRegistry
from app.rag.interfaces.llm_client import LLMClient


logger = logging.getLogger(__name__)


def _extract_final_answer(response_text: str) -> str:
    text = response_text.strip()

    if "</think>" in text:
        text = text.rsplit("</think>", 1)[1].strip()
    elif "<think>" in text:
        text = re.sub(r"<think>.*", "", text, flags=re.DOTALL).strip()

    return text


class OllamaAdapter(LLMClient):

    def __init__(self):

        config = ConfigRegistry.access()

        self.base_url = config.ollama_base_url
        self.model = config.ollama_model

    def generate(self, prompt: str) -> str:

        started_at = time.monotonic()

        try:
            response = httpx.post(
                f"{self.base_url.rstrip('/')}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "think": False,
                    "options": {
                        "num_predict": 200,
                        "num_ctx": 8192,
                        "temperature": 0.3
                    }
                },
                timeout=httpx.Timeout(
                    3000.0,
                    connect=10.0
                )
            )

            logger.info(
                "Ollama generation request completed: model=%s status=%s",
                self.model,
                response.status_code
            )

            response.raise_for_status()
            payload = response.json()

        except httpx.HTTPStatusError as error:
            logger.exception(
                "Ollama HTTP error: model=%s status=%s",
                self.model,
                error.response.status_code
            )
            raise RuntimeError(
                f"Ollama returned HTTP {error.response.status_code}"
            ) from error

        except (httpx.TimeoutException, httpx.RequestError) as error:
            logger.exception(
                "Ollama request failed: model=%s",
                self.model
            )
            raise RuntimeError(
                "Ollama request failed or timed out"
            ) from error

        except ValueError as error:
            logger.exception(
                "Ollama returned invalid JSON: model=%s",
                self.model
            )
            raise RuntimeError(
                "Ollama returned an invalid response"
            ) from error

        duration = time.monotonic() - started_at

        if not isinstance(payload, dict):
            raise RuntimeError("Ollama returned an invalid response")

        answer = payload.get("response")

        if not isinstance(answer, str) or not answer.strip():
            logger.warning(
                "Ollama returned an empty response: model=%s "
                "done=%s done_reason=%s duration=%.2fs",
                self.model,
                payload.get("done"),
                payload.get("done_reason"),
                duration
            )
            raise RuntimeError(
                "Ollama returned an empty generated answer"
            )

        answer = _extract_final_answer(answer)

        if not answer:
            logger.warning(
                "Ollama returned only internal reasoning: model=%s "
                "done_reason=%s duration=%.2fs",
                self.model,
                payload.get("done_reason"),
                duration
            )
            raise RuntimeError(
                "Ollama returned an empty generated answer"
            )

        logger.info(
            "Ollama answer generated: model=%s answer_length=%s duration=%.2fs",
            self.model,
            len(answer.strip()),
            duration
        )

        return answer.strip()
