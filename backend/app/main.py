import sys

# Ensure UTF-8 stdout on Windows to prevent Unicode charmap print errors (e.g. ₹ or regional text)
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
        sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    except Exception:
        pass

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.upload import router as upload_router
from app.api.eligibility import router as eligibility_router
from app.api.planner import router as planner_router

app = FastAPI(
    title="Sahayak AI Backend",
    description="AI Powered Scholarship Assistant",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router, prefix="/upload", tags=["Upload"])
app.include_router(eligibility_router, prefix="/eligibility", tags=["Eligibility"])
app.include_router(planner_router, prefix="/planner", tags=["Planner"])


@app.get("/")
def root():
    return {
        "status": "running",
        "project": "Sahayak AI"
    }
