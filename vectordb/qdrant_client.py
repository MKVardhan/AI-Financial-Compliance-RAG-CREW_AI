from qdrant_client import QdrantClient
from qdrant_client.http.models import (
    Distance,
    VectorParams,
    PointStruct
)

from config import (
    QDRANT_HOST,
    QDRANT_PORT,
    QDRANT_COLLECTION_NAME,
    VECTOR_SIZE
)


class QdrantDB:

    def __init__(self):
        self.client = QdrantClient(
            host=QDRANT_HOST,
            port=QDRANT_PORT
        )

    def create_collection(self):

        collections = self.client.get_collections().collections

        existing = [
            collection.name
            for collection in collections
        ]

        if QDRANT_COLLECTION_NAME not in existing:

            self.client.create_collection(
                collection_name=QDRANT_COLLECTION_NAME,
                vectors_config=VectorParams(
                    size=VECTOR_SIZE,
                    distance=Distance.COSINE
                )
            )

            print(f"Collection '{QDRANT_COLLECTION_NAME}' created.")

        else:
            print(f"Collection '{QDRANT_COLLECTION_NAME}' already exists.")

    def insert_documents(
        self,
        ids: list,
        vectors: list,
        payloads: list
    ):

        points = [

            PointStruct(
                id=id_,
                vector=vector,
                payload=payload
            )

            for id_, vector, payload in zip(
                ids,
                vectors,
                payloads
            )

        ]

        self.client.upsert(
            collection_name=QDRANT_COLLECTION_NAME,
            points=points
        )

    def search(
    self,
    query_vector: list[float],
    top_k: int
        ):

        response = self.client.query_points(
            collection_name=QDRANT_COLLECTION_NAME,
            query=query_vector,
            limit=top_k
    )

        return response.points

    def delete_collection(self):

        self.client.delete_collection(
            collection_name=QDRANT_COLLECTION_NAME
        )

    def collection_info(self):

        return self.client.get_collection(
            collection_name=QDRANT_COLLECTION_NAME
        )