import json
from pathlib import Path

from agents.evaluators.tool_selection import ToolSelectionEvaluator
from agents.evaluators.tool_accuracy import ToolAccuracyEvaluator
from agents.evaluators.workflow_success import WorkflowSuccessEvaluator
from agents.evaluators.steps_efficiency import StepsEfficiencyEvaluator
from agents.evaluators.task_completion import TaskCompletionEvaluator
from agents.evaluators.trajectory_similarity import TrajectorySimilarityEvaluator
from agents.evaluators.latency import LatencyEvaluator


class AgentEvaluationRunner:

    def __init__(self):
        self.tasks = json.loads(Path("data/agent_tasks.json").read_text())
        self.runs = json.loads(Path("cache/agent_runs.json").read_text())
        self.evaluators = {
            "tool_selection": ToolSelectionEvaluator(),
            "tool_accuracy": ToolAccuracyEvaluator(),
            "workflow_success": WorkflowSuccessEvaluator(),
            "steps_efficiency": StepsEfficiencyEvaluator(),
            "task_completion": TaskCompletionEvaluator(),
            "trajectory_similarity": TrajectorySimilarityEvaluator(),
            "latency": LatencyEvaluator(),
        }

    def run(self):
        results = {}
        run_lookup = {run["question"]: run for run in self.runs}
        for task in self.tasks:
            question = task["question"]
            run = run_lookup[question]
            results[question] = {}
            for name, evaluator in self.evaluators.items():
                results[question][name] = evaluator.evaluate(task, run)
        return results