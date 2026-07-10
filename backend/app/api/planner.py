from fastapi import APIRouter
from app.models.profile import ProfileRequest
from app.services.scholarship_service import ScholarshipService

router = APIRouter()

@router.post("/plan")
def create_planner(profile: ProfileRequest):
    return ScholarshipService.build_plan(profile.model_dump())