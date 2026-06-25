from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class ConsistentEvaluator:
    def __init__(self):
        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )
    
    def evaluate(self, context, threshold=0.8):
        runs = context["all_runs"]
        responses = [run["response"]for run in runs.values()]
        if len(responses) < 2: # if only single response is there
            return 1.0
        embeddings = self.model.encode(responses)
        scores = []
        for i in range(len(embeddings)):
            for j in range(i + 1, len(embeddings)):
                similarity = cosine_similarity([embeddings[i]],[embeddings[j]])[0][0]
                scores.append(similarity)
        print(scores)
        avg_score = sum(scores) / len(scores)
        assert avg_score >= threshold, f"Consistency score {avg_score:.2f} is below threshold {threshold}"
        print(f"Consistency Evaluation passed with score: {avg_score:.2f}")
        return round(float(avg_score), 2)
