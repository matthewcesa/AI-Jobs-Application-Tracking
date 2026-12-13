from typing import Literal, Optional
from pydantic import BaseModel

# Describe the file format and the data structure of the job offer JSON files
class JobOffer(BaseModel):
    company: Optional[str]
    role: Optional[str]
    location: Optional[str]
    contract_type: Optional[Literal["internship", "apprenticeship", "permanent", "fixed_term"]]
    start_date: Optional[str]
    duration: Optional[str]
    required_skills: list[str]
    preferred_skills: list[str]