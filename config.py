import os
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# Azure OpenAI Configuration
# ==========================================

AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")

# ==========================================
# Qdrant Configuration
# ==========================================

QDRANT_HOST = os.getenv("QDRANT_HOST")
QDRANT_PORT = int(os.getenv("QDRANT_PORT"))
QDRANT_COLLECTION_NAME = os.getenv("COLLECTION_NAME")

# ==========================================
# Embedding Configuration
# ==========================================

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
VECTOR_SIZE = 384

# ==========================================
# RAG Configuration
# ==========================================

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
TOP_K = 5

# ==========================================
# Document Configuration
# ==========================================

DOCUMENT_PATH = "data/documents"