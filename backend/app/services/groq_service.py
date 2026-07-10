import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model=os.getenv("MODEL_NAME", "llama-3.3-70b-versatile"),
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
    timeout=30,
    max_retries=2,
)

def invoke(prompt: str):
    try:
        response = llm.invoke(prompt)
        return response.content
    except Exception as e:
        print(f"Groq Error: {e}")
        raise