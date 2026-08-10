import os
from dotenv import load_dotenv

load_dotenv()


# # Azure OpenAI
# AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
# AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
# AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
# AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL= os.getenv("OPENAI_MODEL")

DATABASE_URL = os.getenv("DATABASE_URL")



QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", "6333"))
COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "leapgen_knowledge"
)