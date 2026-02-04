
import os
import time
from pinecone import Pinecone, ServerlessSpec
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

class VectorStore:
    def __init__(self):
        self.pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        self.index_name = os.getenv("PINECONE_INDEX_NAME", "resume-screener")
        self.environment = os.getenv("PINECONE_ENVIRONMENT", "us-east-1") # Example default
        self._ensure_index_exists()
        self.index = self.pc.Index(self.index_name)

    def _ensure_index_exists(self):
        if self.index_name not in self.pc.list_indexes().names():
            self.pc.create_index(
                name=self.index_name,
                dimension=1536,
                metric="cosine",
                spec=ServerlessSpec(
                    cloud="aws",
                    region="us-east-1"
                )
            )
            # Wait for index to be ready
            while not self.pc.describe_index(self.index_name).status['ready']:
                time.sleep(1)

    def upsert_vectors(self, vectors: List[Dict[str, Any]]):
        """
        vectors format: [{'id': 'vec1', 'values': [0.1, 0.2, ...], 'metadata': {'genre': 'drama'}}]
        """
        self.index.upsert(vectors=vectors)

    def query_vectors(self, query_vector: List[float], top_k: int = 5, filter: Dict = None):
        return self.index.query(vector=query_vector, top_k=top_k, include_metadata=True, filter=filter)
