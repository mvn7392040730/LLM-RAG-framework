class ToolAccuracyEvaluator:

    def evaluate(self, task, run):
        expected = set(task["expected_tools"])
        actual = {step["tool"] for step in run["steps"]}
        if not actual:
            return 0.0
        return len(expected & actual) / len(actual)
