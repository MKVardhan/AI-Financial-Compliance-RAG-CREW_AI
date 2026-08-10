from config import TOP_K

from rag.embedding import EmbeddingModel
from vectordb.qdrant_client import QdrantDB


class Retriever:

    def __init__(self):

        self.embedder = EmbeddingModel()

        self.db = QdrantDB()

    def retrieve(
        self,
        query: str,
        top_k: int = TOP_K
    ):

        query_vector = self.embedder.embed_text(query)

        results = self.db.search(
            query_vector=query_vector,
            top_k=top_k
        )

        retrieved_chunks = []

        for result in results:

            retrieved_chunks.append({

                "score": result.score,

                "source": result.payload.get("source"),

                "page": result.payload.get("page"),

                "chunk": result.payload.get("chunk")

            })

        return retrieved_chunks