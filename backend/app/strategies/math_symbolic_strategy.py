from app.strategies.execution_strategy import ExecutionStrategy
from app.commands.math_execution_tool import MathExecutionTool

class MathSymbolicStrategy(ExecutionStrategy):

    def __init__(self):

        self.math_tool = MathExecutionTool()

    async def execute(self, request: dict) -> dict:

        expression = request.get("expression")

        if not expression:
            raise ValueError("Expression is required")

        result = self.math_tool.execute(expression)

        return result 