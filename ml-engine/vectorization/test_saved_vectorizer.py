import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_FILE = BASE_DIR / "models" / "tfidf_vectorizer.pkl"

# Load saved vectorizer
vectorizer = joblib.load(MODEL_FILE)

# Test with a sample email
sample_email = ["Your account is suspended. Click here to verify your password."]

sample_vector = vectorizer.transform(sample_email)

print("Vectorizer loaded successfully!")
print("Sample vector shape:", sample_vector.shape)
print("Non-zero features:", sample_vector.nnz)