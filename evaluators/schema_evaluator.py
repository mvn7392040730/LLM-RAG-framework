import json


class SchemaEvaluator:
    def evaluate(self, context):
        try:
            if json.loads(context["response"]):
                return "Valid"
        except Exception:
            return "Invalid"