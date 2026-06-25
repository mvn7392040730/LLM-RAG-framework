class WorkflowSuccessEvaluator:

    def evaluate(self, task, run):
        expected = task["expected_tools"]
        actual = [step["tool"] for step in run["steps"]]
        return float(expected == actual)
