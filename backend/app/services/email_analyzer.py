import re


def analyze_email(sender: str, subject: str, body: str):

    suspicious_keywords = [
        "urgent",
        "verify your account",
        "password",
        "click here",
        "account suspended",
        "bank details",
        "won a prize",
        "claim your reward",
        "limited time"
    ]

    text = f"{sender} {subject} {body}".lower()

    detected_keywords = [
        keyword for keyword in suspicious_keywords
        if keyword in text
    ]

    urls = re.findall(
        r"https?://[^\s<>\"']+",
        text
    )

    risk_score = 0

    risk_score += len(detected_keywords) * 15
    risk_score += len(urls) * 10

    risk_score = min(risk_score, 100)

    if risk_score >= 50:
        risk_level = "High"
    elif risk_score >= 20:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "detected_keywords": detected_keywords,
        "extracted_urls": urls
    }