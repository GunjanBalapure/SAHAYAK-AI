from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from fastapi.responses import JSONResponse
import requests

from app.services.ocr_service import OCRService
from app.graph.workflow import workflow

router = APIRouter()


@router.post("/")
async def upload_document(
    file: UploadFile = File(...),
    email: str = Form(None)
):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    pdf_bytes = await file.read()

    try:
        # ----------------------------------------
        # OCR
        # ----------------------------------------
        ocr_result = OCRService.extract_text(pdf_bytes)

        print("\n========== OCR TEXT ==========")
        print(ocr_result)
        print("==============================\n")

        # ----------------------------------------
        # Initial workflow state
        # ----------------------------------------
        state = {
            "raw_text": ocr_result["text"],
            "profile": {},
            "scholarships": [],
            "roadmap": [],
            "missing_documents": [],
            "eligibility_score": 0,
            "warnings": []
        }

        # ----------------------------------------
        # Run LangGraph
        # ----------------------------------------
        result = workflow.invoke(state)

        print("\n========== PROFILE ==========")
        print(result["profile"])
        print("=============================\n")

        print("\n========== SCHOLARSHIPS ==========")
        print(result["scholarships"])
        print("==================================\n")

        print("\n========== ROADMAP ==========")
        print(result["roadmap"])
        print("=============================\n")

        # ----------------------------------------
        # Email
        # ----------------------------------------
        target_email = (
            email.strip()
            if email and email.strip()
            else "gunjanbalapure04@gmail.com"
        )

        print("Target Email:", target_email)

        # ----------------------------------------
        # n8n Webhook
        # ----------------------------------------

        # IMPORTANT:
        # If workflow is ACTIVE -> use /webhook/
        # If workflow is in TEST mode -> use /webhook-test/

        WEBHOOK_URL = "https://gunjanbalapure.app.n8n.cloud/webhook/sahayak"

        try:
            print("\nSending data to n8n...")

            payload = {
                "email": target_email,
                "name": result["profile"].get("full_name"),
                "profile": result["profile"],
                "scholarships": result["scholarships"],
                "roadmap": result["roadmap"]
            }

            print("Payload:")
            print(payload)

            response = requests.post(
                WEBHOOK_URL,
                json=payload,
                timeout=30
            )

            print("\n========== WEBHOOK ==========")
            print("Status:", response.status_code)
            print("Response:", response.text)
            print("=============================\n")

        except Exception as webhook_error:
            print("\n========== WEBHOOK ERROR ==========")
            print(webhook_error)
            print("===================================\n")

        # ----------------------------------------
        # Return response
        # ----------------------------------------
        return JSONResponse(
            {
                "status": "success",
                "filename": file.filename,
                "profile": result["profile"],
                "scholarships": result["scholarships"],
                "roadmap": result["roadmap"]
            }
        )

    except Exception as e:
        print("\n========== SERVER ERROR ==========")
        print(e)
        print("==================================\n")

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )