class LatencyEvaluator:
    def evaluate(self, context, threshold=3000):
        latency = context.get("latency_ms")
        if latency is None:
            return None
        assert latency <= threshold, (f"Latency {latency} ms exceeded threshold {threshold} ms")
        print(f"Latency evaluation passed: {latency} ms")
        return latency