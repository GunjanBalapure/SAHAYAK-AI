from typing import TypedDict, List, Dict, Any


class ScholarshipState(TypedDict):
    raw_text: str

    profile: Dict[str, Any]

    scholarships: List[Dict[str, Any]]

    roadmap: List[str]

    missing_documents: List[str]

    eligibility_score: int

    warnings: List[str]