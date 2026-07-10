from app.graph.workflow import workflow

state = {
    "raw_text": """
    Name : Gunjan Balapure
    Category : OPEN
    Income : 350000
    State : Maharashtra
    College : MITAOE
    Course : AIML
    Year : Second Year
    """,
    "profile": {},
    "scholarships": [],
    "roadmap": []
}

result = workflow.invoke(state)

print(result)