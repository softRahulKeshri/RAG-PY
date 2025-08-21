import os
from dotenv import load_dotenv

# Load environment variables from .env file if present
load_dotenv()
print(os.getenv("OPENAI_API_KEY"))

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

OPENAI_MODELS = {
    "chat": "gpt-4o-mini",         # for chat-based completions
    "embedding": "text-embedding-3-small",  # for embeddings
    "vision": "gpt-4o",            # if you want multimodal
}
