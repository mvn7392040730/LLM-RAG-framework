from agents.utility import extract_expression


class DynamicPlanner:
    def next_step(self, query, memory, steps):
        used_tools = {step["tool"] for step in steps}
        query = query.lower()

        # weather first
        if ("weather" in query and "weather" not in used_tools):
            return {
                "tool": "weather",
                "input": "London"
            }

        # fahrenheit conversion only after weather
        if ("fahrenheit" in query and "weather" in used_tools and "calculator" not in used_tools):
            celsius = memory.get()["temperature_celsius"]
            return {
                "tool": "calculator",
                "input": f"({celsius} * 9/5) + 32"
            }

        # simple math
        if (not steps and any(op in query for op in ["+", "-", "*", "/"])):
            return {
                "tool": "calculator",
                "input": extract_expression(query)
            }

        # rag
        if not steps:
            return {
                "tool": "rag",
                "input": query
            }

        return None
