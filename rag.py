from pathlib import Path
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

import uuid

#we are giving path to access the knowledge 

BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_DIR = BASE_DIR / "knowledge"

QDRANT_PATH = BASE_DIR / "qdrant_data"


# we areusing all-MinLM-L6-v2

# Converts text into 384-dimensional vectors
model = SentenceTransformer("all-MiniLM-L6-v2")


#

qdrant = QdrantClient(
    path=str(QDRANT_PATH)
)


COLLECTION = "leapgen_knowledge"


# we are loading files 
def load_pdfs():

    documents = []

    pdf_files = list(
        KNOWLEDGE_DIR.glob("*.pdf")
    )

    print(f"Found {len(pdf_files)} PDF files.")

    if not pdf_files:
        print("No PDF files found in knowledge folder.")
        return documents

    for file in pdf_files:

        print(f"Reading: {file.name}")

        reader = PdfReader(file)

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        if text.strip():

            documents.append({
                "source": file.name,
                "text": text
            })

        else:

            print(
                f"Warning: No text extracted from {file.name}"
            )

    return documents


# we are chunking the data 
def chunk_text(text, size=1000):

    chunks = []

    for i in range(
        0,
        len(text),
        size
    ):

        chunk = text[
            i:i + size
        ]

        if chunk.strip():

            chunks.append(chunk)

    return chunks


# we are building rag application 
def build_rag():

    print("\n")
    print("=" * 50)
    print("STARTING RAG INGESTION")
    print("=" * 50)


    # we are loading documents 

    documents = load_pdfs()

    if not documents:

        print("No documents available.")

        return


    print(
        f"\nLoaded {len(documents)} documents."
    )


    # we are chunking the data here 

    chunks = []

    for document in documents:

        document_chunks = chunk_text(
            document["text"]
        )

        print(
            f"{document['source']} "
            f"-> {len(document_chunks)} chunks"
        )

        for chunk in document_chunks:

            chunks.append({

                "text": chunk,

                "source": document["source"]

            })


    print(
        f"\nTotal chunks created: {len(chunks)}"
    )


    if not chunks:

        print("No chunks were created.")

        return


    # creating adrant colletion 

    if not qdrant.collection_exists(
        COLLECTION
    ):

        print(
            f"\nCreating collection: {COLLECTION}"
        )

        qdrant.create_collection(

            collection_name=COLLECTION,

            vectors_config=VectorParams(

                size=384,

                distance=Distance.COSINE

            )

        )

    else:

        print(
            f"\nCollection already exists: "
            f"{COLLECTION}"
        )


    # we are creating emmbeddings using sentence tranformer model

    print("\nCreating embeddings...")

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    embeddings = model.encode(

        texts,

        show_progress_bar=True

    )


    # create qdrant point 

    points = []

    for chunk, embedding in zip(
        chunks,
        embeddings
    ):

        point = PointStruct(

            id=str(uuid.uuid4()),

            vector=embedding.tolist(),

            payload={

                "text": chunk["text"],

                "source": chunk["source"]

            }

        )

        points.append(point)


    # storing data in qdrant 

    print(
        f"\nUploading {len(points)} chunks "
        f"to Qdrant..."
    )

    qdrant.upsert(

        collection_name=COLLECTION,

        points=points

    )


    print("\n" + "=" * 50)
    print("RAG INGESTION COMPLETED")
    print("=" * 50)

    print(
        f"Collection : {COLLECTION}"
    )

    print(
        f"Chunks     : {len(points)}"
    )

    print(
        f"Storage    : {QDRANT_PATH}"
    )

    print("=" * 50)


# here we are keeping limit to 5 simple like top k 

def search(query, limit=5):

    """
    Search the knowledge base using semantic similarity.
    """

    query_vector = model.encode(
        query
    ).tolist()


    results = qdrant.query_points(

        collection_name=COLLECTION,

        query=query_vector,

        limit=limit,

        with_payload=True

    )


    return results.points


# #test setup 

# def test_search():

#     print("\n")
#     print("=" * 50)
#     print("RAG SEARCH TEST")
#     print("=" * 50)

#     query = input(
#         "\nEnter your question: "
#     )


#     results = search(
#         query,
#         limit=5
#     )


#     if not results:

#         print(
#             "\nNo relevant results found."
#         )

#         return


#     print(
#         f"\nFound {len(results)} results:\n"
#     )


#     for index, result in enumerate(
#         results,
#         start=1
#     ):

#         print(
#             f"\n--- RESULT {index} ---"
#         )

#         print(
#             f"Source: "
#             f"{result.payload.get('source')}"
#         )

#         print(
#             f"Score: "
#             f"{result.score:.4f}"
#         )

#         print(
#             f"\n{result.payload.get('text')}"
#         )


# main file 

if __name__ == "__main__":

    build_rag()

    # test_search()