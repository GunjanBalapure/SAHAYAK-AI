import json
from app.services.llm_service import invoke_llm


def identity_agent(state):
    prompt = f"""
You are an AI document extraction assistant.

Extract ONLY the following fields from the given document.
If a field is not explicitly mentioned or cannot be inferred with high confidence from the document, set its value to null.
Do NOT hallucinate or guess any details.
If the student's name is not found, set full_name to null.

Return ONLY valid JSON.

Fields:
- full_name
- age
- gender
- category
- annual_income
- domicile_state
- district
- college
- course
- year
- disability (boolean or null)
- minority (boolean or null)
- documents (list of document names extracted, or null)

Document:

{state["raw_text"]}
"""

    response = invoke_llm(prompt)

    # Remove markdown if Groq returns ```json ... ```
    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    try:
        profile = json.loads(response)
    except Exception:
        profile = {
            "error": "Unable to parse profile",
            "raw_response": response,
        }

    state["profile"] = profile

    return state