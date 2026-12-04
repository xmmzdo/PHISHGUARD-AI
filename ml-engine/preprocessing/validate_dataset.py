import csv
from pathlib import Path
from collections import Counter

csv.field_size_limit(10 * 1024 * 1024)

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "datasets" / "processed" / "cleaned_emails.csv"

labels = Counter()
seen_emails = set()
duplicate_count = 0
total_records = 0
empty_records = 0

with open(INPUT_FILE, "r", encoding="utf-8", newline="") as file:

    reader = csv.DictReader(file)

    print("Columns:", reader.fieldnames)

    for row in reader:

        total_records += 1

        label = row["label"].strip()
        labels[label] += 1

        subject = row["subject"].strip().lower()
        body = row["body"].strip().lower()

        if not subject and not body:
            empty_records += 1

        email_content = subject + " " + body

        if email_content in seen_emails:
            duplicate_count += 1
        else:
            seen_emails.add(email_content)

print("\n" + "=" * 45)
print("CLEANED DATASET VALIDATION")
print("=" * 45)

print("Total records:", total_records)
print("Label distribution:", dict(labels))
print("Remaining duplicates:", duplicate_count)
print("Empty emails:", empty_records)

print("\nValidation checks:")

print("Record count correct:", total_records == 82389)
print("Both labels present:", set(labels.keys()) == {"0", "1"})
print("No duplicates:", duplicate_count == 0)
print("No empty emails:", empty_records == 0)