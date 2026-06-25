class LengthEvaluator:

    def evaluate(self, context, min_words=5):
        response = context["response"]
        length = len(response.split())
        assert length >= min_words, f"Length of answer with temperature {context["temperature"]} fails the criteria. Length: {length}"
        print(f"Length of answer with temperature {context["temperature"]} passed the criteria. Length: {length}")
        return length
