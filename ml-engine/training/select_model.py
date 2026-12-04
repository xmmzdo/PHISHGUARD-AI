import joblib
from pathlib import Path

# Locate the model directory
BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

# Load Logistic Regression
model = joblib.load(
    MODEL_DIR / "logistic_regression.pkl"
)

print("PHISHGUARD AI MODEL LOADED SUCCESSFULLY!")
print("Selected model: Logistic Regression")
# Save the selected model
SELECTED_MODEL_PATH = MODEL_DIR / "phishguard_model.pkl"

joblib.dump(model, SELECTED_MODEL_PATH)

print("\nSELECTED MODEL SAVED SUCCESSFULLY!")
print("Model location:", SELECTED_MODEL_PATH)