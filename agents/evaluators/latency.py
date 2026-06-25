class LatencyEvaluator:

    def evaluate(self, task, run):
        return run.get("latency", 0)