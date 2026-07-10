from app.services.scholarship_service import ScholarshipService

profile = {
    "category": "OPEN",
    "annual_income": 350000,
    "domicile_state": "Maharashtra",
    "minority": False,
    "disability": False,
}

result = ScholarshipService.match_profile(profile)

print(result)