import json
from pathlib import Path


class Retriever:
    def __init__(self, documents_path="data/retrieval_documents.json"):
        self.documents = json.loads(Path(documents_path).read_text())


    def retrieve(self, question: str, top_k: int = 3):
        # retrieving top_k docs available
        return self.documents[:top_k]