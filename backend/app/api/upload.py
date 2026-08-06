import sys
from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, List, Optional

from app.services.ocr_service import OCRService
from app.services.email_service import EmailService
from app.graph.workflow import workflow

router = APIRouter()


def safe_print(*args, **kwargs):
    """Safely print even if terminal has encoding restrictions (e.g. Windows cp1252)"""
    try:
        print(*args, **kwargs)
    except Exception:
        try:
            safe_args = [
                str(a).encode("ascii", errors="backslashreplace").decode("ascii")
                for a in args
            ]
            print(*safe_args, **kwargs)
        except Exception:
            pass


class ResendEmailRequest(BaseModel):
    email: str
    profile: Dict[str, Any] = {}
    scholarships: List[Dict[str, Any]] = []
    roadmap: List[str] = []


@router.post("/")
async def upload_document(
    file: UploadFile = File(...),
    email: Optional[str] = Form(None)
):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    pdf_bytes = await file.read()

    try:
        # ----------------------------------------
        # 1. OCR Extraction
        # ----------------------------------------
        ocr_result = OCRService.extract_text(pdf_bytes)

        safe_print("\n========== OCR EXTRACTED TEXT ==========")
        safe_print(ocr_result.get("text", "")[:300] + ("..." if len(ocr_result.get("text", "")) > 300 else ""))
        safe_print("=========================================\n")

        # ----------------------------------------
        # 2. Initial workflow state
        # ----------------------------------------
        state = {
            "raw_text": ocr_result.get("text", ""),
            "profile": {},
            "scholarships": [],
            "roadmap": [],
            "missing_documents": [],
            "eligibility_score": 0,
            "warnings": []
        }

        # ----------------------------------------
        # 3. Run Multi-Agent LangGraph Workflow
        # ----------------------------------------
        result = workflow.invoke(state)

        safe_print("\n========== EXTRACTED PROFILE ==========")
        safe_print(result.get("profile"))
        safe_print("=======================================\n")

        safe_print("\n========== MATCHED SCHOLARSHIPS =======")
        safe_print(f"Total matched: {len(result.get('scholarships', []))}")
        safe_print("=======================================\n")

        safe_print("\n========== ACTION ROADMAP =============")
        safe_print(result.get("roadmap"))
        safe_print("=======================================\n")

        # ----------------------------------------
        # 4. Direct SMTP Email Delivery
        # ----------------------------------------
        target_email = email.strip() if email and email.strip() else None

        email_status = {
            "sent": False,
            "recipient": None,
            "message": "No email provided."
        }

        if target_email:
            safe_print(f"[API] Delivering report to {target_email} via SMTP...")
            email_status = EmailService.send_scholarship_report(
                to_email=target_email,
                profile=result["profile"],
                scholarships=result["scholarships"],
                roadmap=result["roadmap"]
            )
            safe_print("[API] Email Delivery Result:", email_status)

        # ----------------------------------------
        # 5. Return JSON response
        # ----------------------------------------
        return JSONResponse(
            {
                "status": "success",
                "filename": file.filename,
                "profile": result["profile"],
                "scholarships": result["scholarships"],
                "roadmap": result["roadmap"],
                "email_status": email_status
            }
        )

    except Exception as e:
        safe_print("\n========== SERVER ERROR ==========")
        safe_print(str(e))
        safe_print("==================================\n")

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/resend-email")
async def resend_email_report(payload: ResendEmailRequest):
    if not payload.email or not payload.email.strip():
        raise HTTPException(status_code=400, detail="Recipient email is required.")

    try:
        status = EmailService.send_scholarship_report(
            to_email=payload.email.strip(),
            profile=payload.profile,
            scholarships=payload.scholarships,
            roadmap=payload.roadmap
        )
        return {"status": "success", "email_status": status}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))