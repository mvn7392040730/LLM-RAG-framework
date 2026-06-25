from agents.tools.base_tool import BaseTool


class CalculatorTool(BaseTool):
    name = "calculator"

    def run(self, query: str):
        return str(eval(query))