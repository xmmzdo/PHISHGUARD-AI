import re
from urllib.parse import urlparse


def analyze_email(
    sender: str,
    subject: str,
    body: str,
    ml_prediction: str
):
    """
    Calculate an explainable email risk score using
    ML predictions and rule-based security indicators.
    """

    text = f"{sender} {subject} {body}".lower()

    risk_score = 0
    risk_factors = []
    scoring_details = {}

    # 1. ML prediction
    if ml_prediction.lower() in ["spam/phishing", "phishing", "spam"]:
        risk_score += 25
        risk_factors.append("ML model classified the email as spam/phishing.")
        scoring_details["ml_prediction"] = 25
    else:
        scoring_details["ml_prediction"] = 0

    # 2. Suspicious sender
    suspicious_sender_patterns = [
        "verify",
        "security-alert",
        "support-update",
        "account-warning"
    ]

    sender_lower = sender.lower()

    if any(pattern in sender_lower for pattern in suspicious_sender_patterns):
        risk_score += 20
        risk_factors.append("Sender address contains suspicious wording.")
        scoring_details["sender"] = 20
    else:
        scoring_details["sender"] = 0

    # 3. URL analysis
    urls = re.findall(r"https?://[^\s<>\"']+", text)

    suspicious_url_points = 0

    for url in urls:
        try:
            hostname = urlparse(url).hostname or ""

            if (
                hostname.startswith("xn--")
                or hostname.count("-") >= 3
                or re.search(r"\d+\.\d+\.\d+\.\d+", hostname)
            ):
                suspicious_url_points = 25
                risk_factors.append(
                    f"Potentially suspicious URL detected: {hostname}"
                )

        except ValueError:
            continue

    risk_score += suspicious_url_points
    scoring_details["suspicious_urls"] = suspicious_url_points

    # 4. Suspicious keywords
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

    detected_keywords = [
        keyword for keyword in suspicious_keywords
        if keyword in text
    ]

    keyword_points = min(len(detected_keywords) * 5, 15)

    risk_score += keyword_points

    if detected_keywords:
        risk_factors.append(
            "Suspicious keywords detected: "
            + ", ".join(detected_keywords)
        )

    scoring_details["keywords"] = keyword_points

    # 5. Email behaviour
    behaviour_points = 0

    if "urgent" in text and (
        "password" in text or "verify" in text
    ):
        behaviour_points += 10
        risk_factors.append(
            "Urgent language combined with account or credential requests."
        )

    if "click here" in text and (
        "account" in text or "login" in text
    ):
        behaviour_points += 5
        risk_factors.append(
            "Email encourages clicking a link related to account access."
        )

    behaviour_points = min(behaviour_points, 15)

    risk_score += behaviour_points
    scoring_details["email_behaviour"] = behaviour_points

    # Final score
    risk_score = min(risk_score, 100)

    if risk_score >= 75:
        risk_level = "Critical"
    elif risk_score >= 50:
        risk_level = "High"
    elif risk_score >= 25:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "detected_keywords": detected_keywords,
        "extracted_urls": urls,
        "risk_factors": risk_factors,
        "scoring_details": scoring_details
    }