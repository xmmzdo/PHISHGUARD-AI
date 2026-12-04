import joblib
from pathlib import Path

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

# Locate saved dataset
BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

DATA_FILE = MODEL_DIR / "tfidf_dataset_split.pkl"

# Load training and testing data
dataset = joblib.load(DATA_FILE)

X_train = dataset["X_train"]
X_test = dataset["X_test"]
y_train = dataset["y_train"]
y_test = dataset["y_test"]

print("DATASET LOADED SUCCESSFULLY")
print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)
print("Training labels:", len(y_train))
print("Testing labels:", len(y_test))
# Train Logistic Regression
print("\nTRAINING LOGISTIC REGRESSION...")

logistic_model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

logistic_model.fit(X_train, y_train)

print("Logistic Regression training completed!")
# Train Random Forest
print("\nTRAINING RANDOM FOREST...")

random_forest_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

random_forest_model.fit(X_train, y_train)

print("Random Forest training completed!")
# Save trained models
MODEL_DIR.mkdir(parents=True, exist_ok=True)

joblib.dump(
    logistic_model,
    MODEL_DIR / "logistic_regression.pkl"
)

joblib.dump(
    random_forest_model,
    MODEL_DIR / "random_forest.pkl"
)

print("\nMODELS SAVED SUCCESSFULLY")