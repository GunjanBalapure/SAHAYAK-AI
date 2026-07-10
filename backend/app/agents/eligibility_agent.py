from app.services.scholarship_service import ScholarshipService


def eligibility_agent(state):

    profile = state["profile"]

    matched = ScholarshipService.match_profile(profile)

    state["scholarships"] = matched

    return state