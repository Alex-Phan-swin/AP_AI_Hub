import ast
import operator

import sympy as sp


class MathExecutionTool:

    OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
    }

    UNARY_OPERATORS = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    def execute(self, expression: str):

        tree = ast.parse(expression, mode="eval")

        def evaluate(node):

            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return sp.sympify(node.value)

                raise ValueError("Invalid number")

            if isinstance(node, ast.Name):
                if node.id.isidentifier() and not node.id.startswith("_"):
                    return sp.Symbol(node.id)

                raise ValueError("Invalid variable")

            if isinstance(node, ast.BinOp):
                operation = self.OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported operation")

                return operation(
                    evaluate(node.left),
                    evaluate(node.right)
                )

            if isinstance(node, ast.UnaryOp):
                operation = self.UNARY_OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported operation")

                return operation(evaluate(node.operand))

            raise ValueError("Invalid mathematical expression")

        result = evaluate(tree)

        return {
            "expression": expression,
            "result": str(sp.simplify(result))
        }