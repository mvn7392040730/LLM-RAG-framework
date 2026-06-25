import os
from pathlib import Path
import json
from dotenv import load_dotenv
from google import genai
from tenacity import retry, stop_after_attempt, wait_exponential
from google.genai.errors import ClientError
from retrieval.retriever import Retriever


load_dotenv()


class LLMClient:

    def __init__(self):
        self.cache_file = Path("cache/responses.json")
        self.cache_file.parent.mkdir(parents=True, exist_ok=True)
        if self.cache_file.exists():
            self.cache = json.loads(self.cache_file.read_text())
        else:
            self.cache = {}
        api_key = os.getenv('GEMINI_API_KEY')
        self.client = genai.Client(api_key=api_key)
        # loading golden retrieval docs
        self.retrieval_goldens = json.loads(Path("data/retrieval_goldens.json").read_text())
        self.golden_lookup = {item["question"]: item for item in self.retrieval_goldens}
        self.retriever = Retriever()
    

    @retry(
        stop=stop_after_attempt(5),
        wait=wait_exponential(multiplier=2, min=2, max=30)
    )
    def ask(self, prompt, temperature=0.0):
        temp_key = f"temp_{temperature}"
        if prompt in self.cache and temp_key in self.cache[prompt].get("runs", {}):
            return self.cache[prompt]["runs"][temp_key]["response"]

        try:
            retrieved_docs = self.retriever.retrieve(prompt, top_k=3)
            retrieved_doc_ids = [doc["id"] for doc in retrieved_docs]
            context = "\n\n".join(doc["text"] for doc in retrieved_docs)
            rag_prompt = f"""
            Context:
            {context}
            
            Question:
            {prompt}
            
            Answer the question using only the provided context.
            """

            response = self.client.models.generate_content(
                model='gemini-2.5-flash',contents=rag_prompt, config={"temperature": temperature}
                )
            
            golden = self.golden_lookup.get(prompt, {})
            if golden is None:
                 print(f"Warning: No retrieval golden found for: {prompt}")
                 golden = {}
            if prompt not in self.cache:
                self.cache[prompt] = {
                    "reference_answer": golden.get("reference_answer",""),
                    "relevant_doc_ids": golden.get("relevant_doc_ids",[]),
                    "runs": {}
                }
            self.cache[prompt]["runs"][temp_key] = {
                "response": response.text,
                "retrieved_doc_ids": retrieved_doc_ids,
                "retrieved_contexts": retrieved_docs,
                "model": "gemini-2.5-flash"
                }
            self.cache_file.write_text(
            json.dumps(self.cache, indent=2))
            return response.text
        
        except ClientError as e:
            raise RuntimeError(f"Client error: {e}") from e        
