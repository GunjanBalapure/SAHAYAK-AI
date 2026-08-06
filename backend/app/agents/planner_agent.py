import json

from app.services.llm_service import invoke_llm


def planner_agent(state):
    prompt = f"""
You are an AI Career Planner.

Student Profile:
{json.dumps(state["profile"], indent=2)}

Scholarships Matched:
{json.dumps(state["scholarships"], indent=2)}

Generate a step-by-step action plan roadmap for the student.

Instructions:
1. Examine the Student Profile. If any critical fields (such as full_name, annual_income, domicile_state, category, disability, minority) are missing or null, you MUST add specific steps to the action plan asking the user to provide/upload those missing details (e.g., "Provide annual income certificate to check eligibility", "Specify category category to search caste-specific scholarships").
2. Do not crash, fail, or return generic "Unknown Student" warnings. If name is missing, refer to them as "Student".
3. If profile information is complete, provide standard steps to apply for the matched scholarships, upload certificates, and meet deadlines.

Return ONLY valid JSON list of strings.

Example:
[
  "Provide annual income certificate to check eligibility",
  "Collect and upload Aadhaar Card",
  "Apply for EBC Scholarship before deadline"
]
"""


    response = invoke_llm(prompt)
    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    try:
        roadmap = json.loads(response)
    except Exception:
        roadmap = [response]

    state["roadmap"] = roadmap

    return state