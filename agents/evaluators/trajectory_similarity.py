from difflib import SequenceMatcher


class TrajectorySimilarityEvaluator:

    def evaluate(self, task, run):
        expected = "->".join(task["expected_tools"])
        actual = "->".join(step["tool"] for step in run["steps"])
        return SequenceMatcher(None, expected, actual).ratio()
