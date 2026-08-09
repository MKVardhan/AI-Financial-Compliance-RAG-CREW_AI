import os
import uuid
import fitz

from config import DOCUMENT_PATH

from rag.chunking import TextChunker
from rag.embedding import EmbeddingModel
from vectordb.qdrant_client import QdrantDB


class DocumentIngestor:

    def __init__(self):

        self.chunker = TextChunker()

        self.embedder = EmbeddingModel()

        self.db = QdrantDB()

    def ingest(self):

        self.db.create_collection()

        ids = []

        vectors = []

        payloads = []

        pdf_files = [

            file

            for file in os.listdir(DOCUMENT_PATH)

            if file.endswith(".pdf")

        ]

        for pdf_file in pdf_files:

            pdf_path = os.path.join(
                DOCUMENT_PATH,
                pdf_file
            )

            document = fitz.open(pdf_path)

            print(f"Ingesting: {pdf_file}")

            for page_number in range(len(document)):

                page = document.load_page(page_number)

                text = page.get_text()

                if not text.strip():

                    continue

                chunks = self.chunker.chunk_text(text)

                embeddings = self.embedder.embed_texts(chunks)

                for chunk, embedding in zip(chunks, embeddings):

                    ids.append(str(uuid.uuid4()))

                    vectors.append(embedding)

                    payloads.append(

                        {

                            "source": pdf_file,

                            "page": page_number + 1,

                            "chunk": chunk

                        }

                    )

        self.db.insert_documents(
            ids=ids,
            vectors=vectors,
            payloads=payloads
        )

        print(f"\nInserted {len(ids)} chunks into Qdrant.")