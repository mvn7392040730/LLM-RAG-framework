from agents.planner import Planner
from agents.executor import Executor
from agents.memory import Memory

class Agent:

    def __init__(self):
        self.planner = Planner()
        self.executor = Executor()

    def run(self, query):
        plan = self.planner.plan(query)
        memory = {}
        steps = []
        for step in plan:
            tool = step["tool"]
            if "input" in step:
                tool_input = step["input"]
            else:
                tool_input = step["input_template"].format(**memory)
            result = self.executor.execute(tool, tool_input)
            steps.append({
            "tool": tool,
            "input": tool_input,
            "output": result
            })
            if isinstance(result, dict):
                memory.update(result)
        return {
        "question": query,
        "steps": steps,
        "final_answer": steps[-1]["output"]
        }
