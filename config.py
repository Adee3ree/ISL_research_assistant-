import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY   = os.getenv("GROQ_API_KEY")
COHERE_API_KEY = os.getenv("COHERE_API_KEY")

LLM_MODEL      = "llama-3.3-70b-versatile"
EMBED_MODEL    = "BAAI/bge-small-en-v1.5"

CHUNK_SIZE     = 512
CHUNK_OVERLAP  = 20

DATA_DIR       = "./data"
PERSIST_DIR    = "./storage"

TOP_K_FAST     = 3
TOP_K_DEEP     = 10
RERANK_TOP_N   = 3

SYSTEM_PROMPT  = (
    "You are a specialized assistant for Indian Sign Language research "
    "and 3D pose estimation. Keep answers technical yet concise."
)
