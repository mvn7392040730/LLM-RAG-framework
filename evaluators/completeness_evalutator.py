class CompletenessEvaluator:
    def evaluate(self, context):
        response = context["response"].lower()
        required = context.get("required_concepts", [])
        if not required:
            return "No required concepts needs to be validated."
        for concept in required:
            covered = 0
            if concept.lower() in response:
                covered += 1
        return round(covered / len(required), 2)