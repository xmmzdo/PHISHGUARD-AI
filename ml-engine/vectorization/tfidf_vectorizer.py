import csv

csv.field_size_limit(10 * 1024 * 1024)
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "datasets" / "processed" / "preprocessed_emails.csv"

emails = []
labels = []

# Load dataset
with open(INPUT_FILE, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        emails.append(row["text"])
        labels.append(row["label"])

print("Total emails:", len(emails))

# Split dataset before vectorization
X_train, X_test, y_train, y_test = train_test_split(
    emails,
    labels,
    test_size=0.20,
    random_state=42,
    stratify=labels
)

print("\nDATASET SPLIT")
print("Training emails:", len(X_train))
print("Testing emails:", len(X_test))

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer(
    max_features=10000,
    ngram_range=(1, 2)
)

# Learn vocabulary only from training data
X_train_tfidf = vectorizer.fit_transform(X_train)

# Transform testing data using the learned vocabulary
X_test_tfidf = vectorizer.transform(X_test)

print("\nTF-IDF COMPLETE")
print("Training matrix:", X_train_tfidf.shape)
print("Testing matrix:", X_test_tfidf.shape)
print("Vocabulary size:", len(vectorizer.vocabulary_))

import joblib

# Create model storage directory
MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Save the fitted TF-IDF vectorizer
MODEL_FILE = MODEL_DIR / "tfidf_vectorizer.pkl"

joblib.dump(vectorizer, MODEL_FILE)

print("\nVECTORIZER SAVED")
print("Saved location:", MODEL_FILE)

# Save training and testing data
DATA_FILE = MODEL_DIR / "tfidf_dataset_split.pkl"

dataset = {
    "X_train": X_train_tfidf,
    "X_test": X_test_tfidf,
    "y_train": y_train,
    "y_test": y_test
}

joblib.dump(dataset, DATA_FILE)

print("\nDATASET SPLIT SAVED")
print("Saved location:", DATA_FILE)