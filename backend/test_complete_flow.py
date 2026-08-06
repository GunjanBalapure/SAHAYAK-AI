import sys
import os

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

# Add backend directory to sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.graph.workflow import workflow
from app.services.email_service import EmailService

def test_full_pipeline():
    print("==================================================")
    print("  TESTING SAHAYAK AI PIPELINE (Groq/Gemini + SMTP)")
    print("==================================================")

    sample_doc_text = """
    GOVERNMENT OF MAHARASHTRA
    STUDENT CERTIFICATE & MARKSHEET
    
    Student Name: Priya Sharma
    Category: OPEN
    Annual Family Income: INR 4,50,000
    Domicile State: Maharashtra
    District: Pune
    College: College of Engineering Pune (COEP)
    Degree / Course: B.Tech Computer Engineering
    Current Year: Third Year
    Minority: No
    Disability: No
    """

    state = {
        "raw_text": sample_doc_text,
        "profile": {},
        "scholarships": [],
        "roadmap": [],
        "missing_documents": [],
        "eligibility_score": 0,
        "warnings": []
    }

    print("\n[1] Running Multi-Agent LangGraph Workflow...")
    result = workflow.invoke(state)

    print("\n--- Extracted Profile ---")
    print(result.get("profile"))

    print("\n--- Matched Scholarships ---")
    for s in result.get("scholarships", []):
        print(f" * {s.get('name')} (Max Income: INR {s.get('max_income')}, Category: {s.get('category')})")

    print("\n--- Action Plan Roadmap ---")
    for idx, step in enumerate(result.get("roadmap", []), 1):
        print(f" {idx}. {step}")

    print("\n[2] Testing EmailService Report Dispatch...")
    recipient_email = "student.test@example.com"
    email_status = EmailService.send_scholarship_report(
        to_email=recipient_email,
        profile=result["profile"],
        scholarships=result["scholarships"],
        roadmap=result["roadmap"]
    )
    print("\n--- Email Delivery Status ---")
    print(email_status)

    assert result["profile"].get("full_name") == "Priya Sharma", "Profile full_name extraction failed"
    assert len(result["scholarships"]) > 0, "Expected at least 1 scholarship match for Maharashtra OPEN <= 8L"
    assert len(result["roadmap"]) > 0, "Expected roadmap steps"
    assert email_status["recipient"] == recipient_email, "Email recipient mismatch"

    print("\n==================================================")
    print("  ✅ ALL SAHAYAK AI PIPELINE TESTS PASSED!")
    print("==================================================")

if __name__ == "__main__":
    test_full_pipeline()
