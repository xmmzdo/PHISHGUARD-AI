import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

# Load trained model and vectorizer
model = joblib.load(MODEL_DIR / "phishguard_model.pkl")
vectorizer = joblib.load(MODEL_DIR / "tfidf_vectorizer.pkl")

print("PHISHGUARD AI PREDICTION ENGINE READY!")


def predict_email(email_text):
    email_vector = vectorizer.transform([email_text])

    prediction = model.predict(email_vector)[0]
    probabilities = model.predict_proba(email_vector)[0]

    confidence = max(probabilities) * 100

    if prediction == "1":
        result = "Spam/Phishing"
    else:
        result = "Legitimate"

    return result, confidence


test_emails = [
    {
        "type": "Suspicious Email",
        "text": """
        Congratulations! You have won a free prize.
        Click here immediately to claim your reward.
        """
    },
    {
        "type": "Legitimate Email",
        "text": """
        Hello John,

        Your meeting is scheduled for tomorrow at 10 AM.
        Please review the attached agenda before the meeting.

        Regards,
        HR Department
        """
    }
]

for email in test_emails:
    result, confidence = predict_email(email["text"])

    print("\n================================")
    print("TEST:", email["type"])
    print("Prediction:", result)
    print(f"Confidence: {confidence:.2f}%")
    print("================================")