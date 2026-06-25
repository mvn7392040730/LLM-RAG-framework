from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer


class FaithfulnessEvaluator:
    def __init__(self):
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )
    

    def evaluate(self, context, threshold=0.6):
        retrieved_docs = context.get("retrieved_docs")
        if not retrieved_docs:
            return None
        response = context["response"]
        combined_context = " ".join(retrieved_docs)
        embeddings = self.model.encode([combined_context, response])
        score = cosine_similarity([embeddings[0]],[embeddings[1]])[0][0]
        score = round(float(score), 2)
        assert score >= threshold, f"Faithfulness score {score} is below threshold {threshold}"
        print(f"Faithfulness passed with score: {score}")
        return score