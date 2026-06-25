from agents.tools.calculator_tool import CalculatorTool
from agents.tools.rag_tool import RagTool
from agents.tools.search import SearchTool
from agents.tools.weather import WeatherTool


TOOLS = {
    "calculator": CalculatorTool(),
    "rag": RagTool(),
    "search": SearchTool(),
    "weather": WeatherTool(),
}