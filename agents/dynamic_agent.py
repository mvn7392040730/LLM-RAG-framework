from agents.executor import Executor
from agents.memory import Memory
from agents.dynamic_planner import DynamicPlanner


class DynamicAgent:

    def __init__(self):
        self.planner = DynamicPlanner()
        self.executor = Executor()

    def run(self, query):
        memory = Memory()
        steps = []
        while True:
            step = self.planner.next_step(query, memory, steps)
            if step is None:
                break
            result = self.executor.execute(step["tool"],step["input"])
            steps.append(
                {
                    "tool": step["tool"],
                    "input": step["input"],
                    "output": result
                }
            )
            if isinstance(result, dict):
                memory.update(result)
        return {
            "question": query,
            "steps": steps,
            "final_answer": steps[-1]["output"]
            if steps else None
        }