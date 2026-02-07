from decouple import config

PROJECT_ID = config("PROJECT_ID", default="gce-dev-483717")
LOCATION = config("LOCATION", default="europe-central2")
QDRANT_URL = config("QDRANT_URL", default="http://localhost:6333")
COLLECTION = config("COLLECTION", default="incidents")
VECTOR_SIZE = config("VECTOR_SIZE", default=768, cast=int)
EMBEDDING_MODEL = config("EMBEDDING_MODEL", default="text-multilingual-embedding-002")
LLM_MODEL = config("LLM_MODEL", default="gemini-2.5-pro")
