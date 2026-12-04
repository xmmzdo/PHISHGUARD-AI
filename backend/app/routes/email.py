from fastapi import APIRouter, UploadFile, File, HTTPException

from app.models.email_schema import EmailAnalysisRequest
from app.services.email_analyzer import analyze_email
from app.services.ml_predictor import predict_email
from app.services.email_parser import parse_email_file
from app.services.indicator_extractor import (
    extract_urls,
    extract_domains,
    extract_sender_info
)


router = APIRouter(
    prefix="/email",
    tags=["Email Analysis"]
)


def perform_email_analysis(sender: str, subject: str, body: str):
    """
    Perform ML prediction, risk scoring and indicator extraction.
    """

    # 1. Machine Learning prediction
    ml_result = predict_email(
        subject=subject,
        body=body
    )

    # 2. Combined ML and rule-based risk analysis
    rule_result = analyze_email(
        sender=sender,
        subject=subject,
        body=body,
        ml_prediction=ml_result["prediction"]
    )

    # 3. Extract URLs and domains
    email_text = f"{subject} {body}"

    urls = extract_urls(email_text)
    domains = extract_domains(urls)

    # 4. Extract sender intelligence
    sender_info = extract_sender_info(sender)

    # 5. Return complete analysis
    return {
        "ml_prediction": ml_result["prediction"],
        "ml_confidence": ml_result["confidence"],

        "risk_score": rule_result["risk_score"],
        "risk_level": rule_result["risk_level"],

        "risk_factors": rule_result["risk_factors"],
        "scoring_details": rule_result["scoring_details"],

        "detected_keywords": rule_result["detected_keywords"],

        "extracted_urls": urls,
        "extracted_domains": domains,

        "sender_intelligence": sender_info
    }


@router.post("/analyze")
def analyze_email_endpoint(request: EmailAnalysisRequest):
    """
    Analyze email content submitted through the API.
    """

    return perform_email_analysis(
        sender=request.sender or "",
        subject=request.subject or "",
        body=request.body
    )


@router.post("/upload")
async def upload_email(file: UploadFile = File(...)):
    """
    Upload and analyze an EML email file.
    """

    if not file.filename or not file.filename.lower().endswith(".eml"):
        raise HTTPException(
            status_code=400,
            detail="Only .eml files are supported."
        )

    file_content = await file.read(5 * 1024 * 1024 + 1)

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    if len(file_content) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the 5 MB limit."
        )

    try:
        parsed_email = parse_email_file(file_content)

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to parse the uploaded email file."
        )

    # Analyze the parsed email
    analysis = perform_email_analysis(
        sender=parsed_email["sender"],
        subject=parsed_email["subject"],
        body=parsed_email["body"]
    )

    return {
        "email_details": {
            "sender": parsed_email["sender"],
            "receiver": parsed_email["receiver"],
            "subject": parsed_email["subject"],
            "date": parsed_email["date"],
            "body": parsed_email["body"]
        },

        "analysis": analysis
    }