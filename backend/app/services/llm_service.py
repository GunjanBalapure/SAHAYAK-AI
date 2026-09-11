import os
from pathlib import Path
from dotenv import load_dotenv
from app.services.groq_service import invoke as groq_invoke
from app.services.gemini_service import GeminiService

load_dotenv()
backend_env = Path(__file__).resolve().parent.parent.parent / ".env"
if backend_env.exists():
    load_dotenv(dotenv_path=backend_env)


def invoke_llm(prompt: str) -> str:
    """
    Unified LLM caller that handles Groq and Gemini with intelligent fallback.
    """
    provider = os.getenv("AI_PROVIDER", "auto").lower().strip()
    groq_key = os.getenv("GROQ_API_KEY", "").strip()
    gemini_key = os.getenv("GEMINI_API_KEY", "").strip()

    # Explicit provider selection
    if provider == "gemini":
        if not gemini_key:
            raise RuntimeError("AI_PROVIDER is set to 'gemini', but GEMINI_API_KEY is not configured in backend/.env or Render secrets.")
        try:
            return GeminiService.invoke(prompt)
        except Exception as e:
            raise RuntimeError(f"Gemini request failed: {e}") from e

    if provider == "groq":
        try:
            return groq_invoke(prompt)
        except Exception as e:
            print(f"[LLMService] Groq failed: {e}. Attempting fallback to Gemini...")
            if gemini_key:
                return GeminiService.invoke(prompt)
            raise

    # Auto mode: prefer Gemini when configured, then fall back to Groq.
    if gemini_key:
        try:
            return GeminiService.invoke(prompt)
        except Exception as e:
            print(f"[LLMService] Gemini failed: {e}. Attempting fallback to Groq...")
            if groq_key:
                return groq_invoke(prompt)
            raise

    if groq_key:
        try:
            return groq_invoke(prompt)
        except Exception as e:
            print(f"[LLMService] Groq failed: {e}. Attempting fallback to Gemini...")
            if gemini_key:
                return GeminiService.invoke(prompt)
            raise

    raise RuntimeError("No valid AI API key found. Please set GROQ_API_KEY or GEMINI_API_KEY in backend/.env")
