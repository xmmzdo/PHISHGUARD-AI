import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

logistic_model = joblib.load(
    MODEL_DIR / "logistic_regression.pkl"
)

random_forest_model = joblib.load(
    MODEL_DIR / "random_forest.pkl"
)

print("Logistic Regression loaded successfully!")
print("Random Forest loaded successfully!")