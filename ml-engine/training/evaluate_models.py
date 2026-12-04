import joblib
from pathlib import Path

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)
# Locate model directory
BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

# Load saved dataset
dataset = joblib.load(MODEL_DIR / "tfidf_dataset_split.pkl")

X_test = dataset["X_test"]
y_test = dataset["y_test"]

# Load trained models
logistic_model = joblib.load(
    MODEL_DIR / "logistic_regression.pkl"
)

random_forest_model = joblib.load(
    MODEL_DIR / "random_forest.pkl"
)

print("MODELS AND TEST DATA LOADED SUCCESSFULLY")
print("Testing emails:", X_test.shape[0])
# Generate predictions using Logistic Regression
logistic_predictions = logistic_model.predict(X_test)

# Generate predictions using Random Forest
random_forest_predictions = random_forest_model.predict(X_test)

print("\nPREDICTIONS GENERATED SUCCESSFULLY")
print("Logistic Regression predictions:", len(logistic_predictions))
print("Random Forest predictions:", len(random_forest_predictions))

# Evaluate Logistic Regression
print("\n========== LOGISTIC REGRESSION ==========")

print("Accuracy:", accuracy_score(y_test, logistic_predictions))

print("Precision:", precision_score(
    y_test, logistic_predictions, pos_label="1"
))

print("Recall:", recall_score(
    y_test, logistic_predictions, pos_label="1"
))

print("F1-Score:", f1_score(
    y_test, logistic_predictions, pos_label="1"
))


# Evaluate Random Forest
print("\n========== RANDOM FOREST ==========")

print("Accuracy:", accuracy_score(y_test, random_forest_predictions))

print("Precision:", precision_score(
    y_test, random_forest_predictions, pos_label="1"
))

print("Recall:", recall_score(
    y_test, random_forest_predictions, pos_label="1"
))

print("F1-Score:", f1_score(
    y_test, random_forest_predictions, pos_label="1"
))

# Confusion Matrix - Logistic Regression
print("\n========== LOGISTIC REGRESSION CONFUSION MATRIX ==========")

print(confusion_matrix(
    y_test,
    logistic_predictions,
    labels=["0", "1"]
))


# Confusion Matrix - Random Forest
print("\n========== RANDOM FOREST CONFUSION MATRIX ==========")

print(confusion_matrix(
    y_test,
    random_forest_predictions,
    labels=["0", "1"]
))
# Classification Report - Logistic Regression
print("\n========== LOGISTIC REGRESSION REPORT ==========")

print(classification_report(
    y_test,
    logistic_predictions,
    labels=["0", "1"],
    target_names=["Legitimate", "Spam/Phishing"],
    zero_division=0
))


# Classification Report - Random Forest
print("\n========== RANDOM FOREST REPORT ==========")

print(classification_report(
    y_test,
    random_forest_predictions,
    labels=["0", "1"],
    target_names=["Legitimate", "Spam/Phishing"],
    zero_division=0
))