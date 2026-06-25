import re
class KeywordEvaluator:
    def evaluate(self, context, threshold=0.3):
        response = context["response"]
        expected = context["expected"]
        response_words = set(
            re.findall(r"\w+", response.lower())
        )
        expected_words = set(
            re.findall(r"\w+", expected.lower())
        )
        if not expected_words:
            return 0.0
        overlap = response_words.intersection(expected_words)
        score = len(overlap) / len(expected_words)
        assert score >= threshold, (f"Keyword score {score:.2f} is below threshold {threshold}")
        print(f"keyword Evaluation passed with score: {score}")
        return round(score, 2)