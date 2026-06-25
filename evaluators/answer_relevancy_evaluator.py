from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

class AnswerRelevancyEvaluator:
    def __init__(self):
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )
    
    
    def evaluate(self, context, threshold=0.6):
        question = context["question"]
        response = context["response"]
        embeddings = self.model.encode([question, response])
        score = cosine_similarity([embeddings[0]],[embeddings[1]])[0][0]
        score = round(float(score), 2)
        assert score >= threshold, f"Answer relevancy score {score} is below threshold {threshold}"
        print(f"Answer relevancy passed with score: {score}")
        return score