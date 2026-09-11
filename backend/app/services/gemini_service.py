import os
from pathlib import Path
import requests
from dotenv import load_dotenv

load_dotenv()
backend_env = Path(__file__).resolve().parent.parent.parent / ".env"
if backend_env.exists():
    load_dotenv(dotenv_path=backend_env)


class GeminiService:
    @staticmethod
    def invoke(prompt: str, model: str = None) -> str:
        api_key = os.getenv("GEMINI_API_KEY", "").strip()
        if not api_key:
            raise ValueError("GEMINI_API_KEY is not set in backend/.env")

        # Keep compatibility with older deployments that still set retired Gemini
        # model names, but use the currently supported Gemini 3.5 Flash Lite model.
        requested_model = (model or os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")).strip()
        requested_model = requested_model.replace("models/", "")
        if requested_model in {"gemini-2.5-pro", "gemini-3.1-pro-preview", "gemini-3.8-flash", "gemini-1.5-flash-lite", "gemini-3.1-flash-lite", "gemini-2.0-flash-lite"}:
            requested_model = "gemini-3.5-flash-lite"

        model_name = requested_model or "gemini-3.5-flash-lite"
        
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
        
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.1,
                "topP": 0.95,
                "maxOutputTokens": 2048,
            }
        }

        response = requests.post(url, json=payload, timeout=30)
        
        if response.status_code != 200:
            raise RuntimeError(f"Gemini API Error ({response.status_code}): {response.text}")
        
        data = response.json()
        try:
            candidates = data.get("candidates", [])
            if not candidates:
                raise ValueError("No candidates returned by Gemini API")
            parts = candidates[0]["content"]["parts"]
            return parts[0]["text"]
        except (KeyError, IndexError) as e:
            raise ValueError(f"Failed to parse Gemini response: {e}")
