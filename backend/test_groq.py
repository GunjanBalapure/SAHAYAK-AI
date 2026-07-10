from app.services.groq_service import invoke

response = invoke(
    "Reply with exactly: Groq connection successful."
)

print(response)