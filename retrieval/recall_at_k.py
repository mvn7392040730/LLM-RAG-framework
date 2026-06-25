class RecallAtK:

    def evaluate(self, context):
        relevant = set(context["relevant_doc_ids"])
        retrieved = set(context["retrieved_doc_ids"])

        if not relevant:
            return 0.0

        hits = len(relevant.intersection(retrieved))

        return round(hits / len(relevant), 2)