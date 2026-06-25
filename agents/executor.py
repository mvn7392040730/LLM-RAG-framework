from agents.tools.registry import TOOLS


class Executor:

    def execute(self, tool_name, query):
        tool = TOOLS[tool_name]
        return tool.run(query)