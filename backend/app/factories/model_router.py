from app.strategies.execution_strategy import ExecutionStrategy
from app.strategies.math_symbolic_strategy import MathSymbolicStrategy
from app.strategies.vision_analysis_strategy import VisionAnalysisStrategy

class ModelRouter:

    def __init__(self):

        self.strategies = {
            "math": MathSymbolicStrategy(),
            "vision": VisionAnalysisStrategy()
        }

    def create_execution(self, strategy: str) -> ExecutionStrategy:

        execution = self.strategies.get(strategy)

        if execution is None:
            raise ValueError(
                f"Unsupported execution strategy: {strategy}"
            )

        return execution