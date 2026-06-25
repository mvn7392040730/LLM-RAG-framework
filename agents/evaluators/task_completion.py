class TaskCompletionEvaluator:
    def evaluate(self, task, run):
        expected = str(task["expected_answer"]).lower()
        actual = str(run["final_answer"]).lower()
        return float(expected in actual)
