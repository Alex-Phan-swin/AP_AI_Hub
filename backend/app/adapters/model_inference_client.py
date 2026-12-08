from abc import ABC, abstractmethod

class ModelInferenceClient(ABC):

    @abstractmethod
    async def access(self, image_path: str, prompt: str) -> dict:
        pass
    