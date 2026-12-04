import csv
from pathlib import Path
from collections import Counter

csv.field_size_limit(10 * 1024 * 1024)

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "datasets" / "processed" / "preprocessed_emails.csv"

labels = Counter()
total_records = 0
empty_text = 0

with open(INPUT_FILE, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    print("Columns:", reader.fieldnames)

    for row in reader:
        total_records += 1

        labels[row["label"]] += 1

        if not row["text"].strip():
            empty_text += 1

print("\n" + "=" * 40)
print("PREPROCESSING VALIDATION")
print("=" * 40)

print("Total records:", total_records)
print("Label distribution:", dict(labels))
print("Empty text records:", empty_text)

print("\nValidation checks:")
print("Correct record count:", total_records == 82389)
print("Both labels present:", set(labels.keys()) == {"0", "1"})
print("No empty text:", empty_text == 0)