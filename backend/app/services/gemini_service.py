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

        # Keep compatibility with older deployments that still set the retired
        # gemini-2.5-pro model name, but prefer the currently supported
        # gemini-3.1-pro-preview model for new users.
        requested_model = (model or os.getenv("GEMINI_MODEL", "gemini-3.1-pro-preview")).strip()
        requested_model = requested_model.replace("models/", "")
        if requested_model == "gemini-2.5-pro":
            requested_model = "gemini-3.1-pro-preview"

        model_name = requested_model or "gemini-3.1-pro-preview"
        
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
