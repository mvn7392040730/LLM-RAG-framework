class HallucinationEvaluator:
    def evaluate(self, context, threshold=0.2):
        faithfulness = context.get("faithfulness")
        if faithfulness is None:
            similarity = context.get("similarity")
            if similarity is None:
                return None
            score = round(1 - similarity, 2)
        else:
            score = round(1 - faithfulness, 2)
        assert score <= threshold, f"Hallucination score {score} exceeds threshold {threshold}"
        print(f"Hallucination evaluation passed. Score: {score}")
        return score