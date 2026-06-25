from agents.utility import extract_expression
class Planner:

    def plan(self, query):
        if "weather" in query.lower():
            return [
            {
                "tool": "weather",
                "input": "London"
            },
            {
                "tool": "calculator",
                "input_template": "({temperature_celsius} * 9/5) + 32"
            }
            ]
        if any(op in query for op in ["+", "-", "*", "/"]):
            return [
            {
                "tool": "calculator",
                "input": extract_expression(query)
            }
        ]
        return [
        {
            "tool": "rag",
            "input": query
        }
        ]