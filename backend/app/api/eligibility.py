from fastapi import APIRouter
from app.models.profile import ProfileRequest
from app.services.scholarship_service import ScholarshipService

router = APIRouter()

@router.post("/match")
def match_eligibility(profile: ProfileRequest):
    return ScholarshipService.match_profile(profile.model_dump())