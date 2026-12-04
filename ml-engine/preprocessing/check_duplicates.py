import csv
from pathlib import Path
from collections import defaultdict

csv.field_size_limit(10 * 1024 * 1024)

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "datasets" / "processed" / "combined_emails.csv"

email_labels = defaultdict(set)

with open(INPUT_FILE, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:

        email_content = (
            row["subject"].strip().lower()
            + " "
            + row["body"].strip().lower()
        )

        email_labels[email_content].add(row["label"].strip())

conflicting_duplicates = 0
normal_duplicates = 0

for labels in email_labels.values():
    if len(labels) > 1:
        conflicting_duplicates += 1

    elif len(labels) == 1:
        normal_duplicates += 1

print("=" * 45)
print("DUPLICATE LABEL ANALYSIS")
print("=" * 45)

print("Unique email groups:", len(email_labels))
print("Groups with consistent labels:", normal_duplicates)
print("Groups with conflicting labels:", conflicting_duplicates)