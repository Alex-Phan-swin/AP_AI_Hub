from abc import ABC, abstractmethod 

class ExecutionStrategy(ABC):

    @abstractmethod
    async def execute(self, request: dict) -> dict:
        pass