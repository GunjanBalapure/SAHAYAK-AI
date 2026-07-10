from pydantic import BaseModel


class ProfileRequest(BaseModel):
    full_name: str = ""
    age: int = 0
    gender: str = ""
    category: str = ""
    annual_income: int = 0
    domicile_state: str = ""
    district: str = ""
    college: str = ""
    course: str = ""
    year: str = ""
    disability: bool = False
    minority: bool = False