import html
import re
import unicodedata
import joblib

from pathlib import Path


# Locate the project root
BASE_DIR = Path(__file__).resolve().parents[3]

# Locate trained ML artifacts
MODEL_DIR = BASE_DIR / "ml-engine" / "models"

MODEL_PATH = MODEL_DIR / "phishguard_model.pkl"
VECTORIZER_PATH = MODEL_DIR / "tfidf_vectorizer.pkl"


# Load the trained model and vectorizer
model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)


def clean_text(text: str) -> str:
    """
    Apply the same basic text-cleaning operations
    used during ML model training.
    """

    if not isinstance(text, str):
        return ""

    text = html.unescape(text)
    text = unicodedata.normalize("NFKC", text)
    text = text.lower()
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def predict_email(subject: str, body: str):
    """
    Predict whether an email is legitimate
    or spam/phishing using Logistic Regression.
    """

    email_text = f"{subject} {body}"

    cleaned_text = clean_text(email_text)

    email_vector = vectorizer.transform([cleaned_text])

    prediction = model.predict(email_vector)[0]

    probabilities = model.predict_proba(email_vector)[0]

    confidence = float(max(probabilities) * 100)

    if prediction == "1":
        result = "Spam/Phishing"
    else:
        result = "Legitimate"

    return {
        "prediction": result,
        "confidence": round(confidence, 2)
    }


print("PHISHGUARD AI ML SERVICE LOADED!")
print("Model: Logistic Regression")
print("Vectorizer: TF-IDF")