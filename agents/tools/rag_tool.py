from llm.llm_client import LLMClient


class RagTool:
    name = "rag"

    def __init__(self):
        self.client = LLMClient()

    def run(self, query: str):
        return self.client.ask(query)