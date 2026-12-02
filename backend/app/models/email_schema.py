from pydantic import BaseModel, EmailStr
from typing import Optional


class EmailAnalysisRequest(BaseModel):
    sender: Optional[str] = None
    subject: Optional[str] = None
    body: str


class EmailAnalysisResponse(BaseModel):
    prediction: str
    confidence: float
    risk_level: str
    message: str