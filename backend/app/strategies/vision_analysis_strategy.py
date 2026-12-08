from app.strategies.execution_strategy import ExecutionStrategy
from app.adapters.http_model_adapter import LocalModelAdapter


class VisionAnalysisStrategy(ExecutionStrategy):

    def __init__(self):

        self.model_client = LocalModelAdapter()

    async def execute(self, request: dict) -> dict:

        image_path = request.get("image_path")
        prompt = request.get(
            "prompt",
            "Describe the image."
        )

        if not image_path:
            raise ValueError("Image path is required")

        result = await self.model_client.access(
            image_path,
            prompt
        )

        return result