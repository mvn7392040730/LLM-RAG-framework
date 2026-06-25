import json
from pathlib import Path
from utils.csv_reader import load_dataset
from evaluators.keyword_evaluator import KeywordEvaluator
from evaluators.consistency_evaluator import ConsistentEvaluator
from evaluators.length_evaluator import LengthEvaluator
from evaluators.schema_evaluator import SchemaEvaluator
from evaluators.similarity_evaluator import SimilarEvaluator
from evaluators.completeness_evalutator import CompletenessEvaluator
from evaluators.latency_evaluators import LatencyEvaluator
from evaluators.safety_evaluator import SafetyEvaluator
from evaluators.hallucination_evaluatro import HallucinationEvaluator
from evaluators.answer_relevancy_evaluator import AnswerRelevancyEvaluator
from evaluators.faithfulness_evaluator import FaithfulnessEvaluator
from retrieval.precision_at_k import PrecisionAtK
from retrieval.recall_at_k import RecallAtK


class EvaluationEngine:
    def __init__(self, cache_path="cache/responses.json"):
        self.data = json.loads(Path(cache_path).read_text())
        self.evaluators = {
            "length": LengthEvaluator(),
            "keyword": KeywordEvaluator(),
            "similarity": SimilarEvaluator(),
            "consistency": ConsistentEvaluator(),
            "schema": SchemaEvaluator(),
            "completeness": CompletenessEvaluator(),
            "latency": LatencyEvaluator(),
            "safety": SafetyEvaluator(),
            "hallucination": HallucinationEvaluator(),
            "answerRelevancy": AnswerRelevancyEvaluator(),
            "faithfulness": FaithfulnessEvaluator(),
            "precision": PrecisionAtK(),
            "recall": RecallAtK(),
        }
        self.dataset = dict(
            load_dataset("data/qa_set.csv")
        )
        print(self.dataset)
    

    def get_required_concepts(self, question):
        concepts = {question: ["container","network","storage","ip address"]}
        return concepts.get(question, [])
    

    def run(self):
        results = {}
        
        for question, payload in self.data.items():
            results[question] = {}
            
            for temp, run_data in payload["runs"].items():
                response = run_data["response"]
                expected = self.dataset.get(question, "")
                context = {
                    "question": question,
                    "response": response,
                    "expected": expected,
                    "temperature": temp,
                    "all_runs": payload["runs"],
                    "required_concepts": self.get_required_concepts(question),
                    "relevant_doc_ids": payload.get("relevant_doc_ids", []),
                    "retrieved_doc_ids": run_data.get("retrieved_doc_ids", []),
                }
                results[question][temp] = {}
                for name, evaluator in self.evaluators.items():
                    print(f"Performing {name} evaluation")
                    score = evaluator.evaluate(context)
                    results[question][temp][name] = score
        return results
        