import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load .env from multiple candidate paths
load_dotenv()
backend_env = Path(__file__).resolve().parent.parent.parent / ".env"
if backend_env.exists():
    load_dotenv(dotenv_path=backend_env)

_llm_instance = None

def get_groq_llm():
    global _llm_instance
    if _llm_instance is None:
        api_key = os.getenv("GROQ_API_KEY", "").strip()
        if not api_key:
            raise ValueError("GROQ_API_KEY is not set in environment or backend/.env")
        _llm_instance = ChatGroq(
            model=os.getenv("MODEL_NAME", "llama-3.3-70b-versatile"),
            api_key=api_key,
            temperature=0,
            timeout=30,
            max_retries=2,
        )
    return _llm_instance

def invoke(prompt: str) -> str:
    try:
        llm = get_groq_llm()
        response = llm.invoke(prompt)
        return response.content
    except Exception as e:
        print(f"[GroqService] Error: {e}")
        raise