class StepsEfficiencyEvaluator:

    def evaluate(self, task, run):
        expected = task["expected_steps"]
        actual = len(run["steps"])
        if actual == 0:
            return 0.0
        return min(expected / actual, 1.0)