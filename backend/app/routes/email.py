from fastapi import APIRouter
from app.models.email_schema import (
    EmailAnalysisRequest,
    EmailAnalysisResponse
)
from app.services.email_analyzer import analyze_email

router = APIRouter(
    prefix="/email",
    tags=["Email Analysis"]
)


@router.post("/analyze")
def analyze_email_endpoint(request: EmailAnalysisRequest):

    result = analyze_email(
        sender=request.sender or "",
        subject=request.subject or "",
        body=request.body
    )

    if result["risk_level"] == "High":
        prediction = "Phishing"
    elif result["risk_level"] == "Medium":
        prediction = "Suspicious"
    else:
        prediction = "Likely Legitimate"

    return {
        "prediction": prediction,
        "risk_score": result["risk_score"],
        "risk_level": result["risk_level"],
        "detected_keywords": result["detected_keywords"],
        "extracted_urls": result["extracted_urls"]
    }