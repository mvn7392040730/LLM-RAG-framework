import json
from pathlib import Path

from agents.agent import Agent
from agents.evaluators.evaluator_runner import AgentEvaluationRunner


def test_agent_execution():
    tasks = json.loads(Path("data/agent_tasks.json").read_text())
    agent = Agent()
    results = []
    for task in tasks:
        output = agent.run(task["question"])
        print(f"\nQuestion: {task['question']}")
        print(f"Output: {output}")
        results.append(output)
        Path("cache/agent_runs.json").write_text(json.dumps(results, indent=2))

    assert len(results) == len(tasks)
    assert len(results) == len(tasks)


def test_agent_evaluation():
    runner = AgentEvaluationRunner()
    results = runner.run()
    print(results)
    assert results
    Path("cache/agent_evaluation.json").write_text(json.dumps(results, indent=2))