from agents.tools.base_tool import BaseTool


class WeatherTool(BaseTool):
    name = "weather"
    def run(self, query: str):
        # mock implementation
        return {
            "city": "London",
            "temperature_celsius": 22
        }