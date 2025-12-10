import os
from dotenv import load_dotenv

load_dotenv()

class AppConfig:
    MODEL_PROVIDER = "ollama"
    OLLAMA_MODEL = "deepseek-r1:8b"
    OPENAI_MODEL = "gpt-4o-mini"
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
