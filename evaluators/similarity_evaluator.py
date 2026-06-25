from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class SimilarEvaluator:
    def __init__(self):
            self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
            )


    def evaluate(self, context, threshold=0.75):
        response = context["response"]
        expected = context["expected"]
        response_embedding = self.model.encode([response])
        expected_embedding = self.model.encode([expected])
        score = cosine_similarity(
            response_embedding,
            expected_embedding
        )[0][0]
        assert score >= threshold, f"Similarity score {score:.2f} is below threshold {threshold}"
        print(f"Similar Evaluation passed with score: {round(float(score), 2)}")
        return round(float(score), 2)