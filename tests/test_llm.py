from llm.llm_client import LLMClient
import pytest
from utils.csv_reader import load_dataset
from evaluators.evaluators_runner import EvaluationEngine

dataset = load_dataset("data/qa_set.csv")[:1]


# @pytest.mark.parametrize("question,expected_answer", dataset, ids=[q for q, _ in dataset])
# def test_llm_response(question, expected_answer):
#     client = LLMClient()
#     response_low = client.ask(question, temperature=0.0)
#     response_high = client.ask(question, temperature=1.0)
#     print(f"Question: {question}")
#     print(f"Actual output at low temp: {response_low}")
#     print(f"Actual output at high temp: {response_high}")
#     assert response_low
#     assert response_high


def test_full_evaluation():
    engine = EvaluationEngine()
    results = engine.run()
    assert results
    print(results)