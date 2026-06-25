class ToolSelectionEvaluator:

    def evaluate(self, task, run):
        expected = set(task["expected_tools"])
        actual = {step["tool"] for step in run["steps"]}
        if not expected:
            return 1.0
        return len(expected & actual) / len(expected)