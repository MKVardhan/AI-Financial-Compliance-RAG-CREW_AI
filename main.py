# testing ingestion
from rag.ingest import DocumentIngestor

ingestor = DocumentIngestor()

ingestor.ingest()


# Testing collection
from vectordb.qdrant_client import QdrantDB

db = QdrantDB()

print(db.collection_info())



# Testing Retrieval
from rag.retrieve import Retriever

retriever = Retriever()

results = retriever.retrieve(
    "What is the password policy?"
)

for result in results:

    print(result["source"])

    print(result["page"])

    print(result["score"])

    print(result["chunk"])

    print("-" * 50)