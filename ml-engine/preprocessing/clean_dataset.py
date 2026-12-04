import csv
from pathlib import Path

csv.field_size_limit(10 * 1024 * 1024)

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "datasets" / "processed" / "combined_emails.csv"
OUTPUT_FILE = BASE_DIR / "datasets" / "processed" / "cleaned_emails.csv"

seen_emails = set()

total_records = 0
duplicate_records = 0
cleaned_records = 0

with open(INPUT_FILE, "r", encoding="utf-8", newline="") as infile:

    reader = csv.DictReader(infile)

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as outfile:

        writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)
        writer.writeheader()

        for row in reader:

            total_records += 1

            # Normalise subject and body for comparison
            email_content = (
                row["subject"].strip().lower()
                + " "
                + row["body"].strip().lower()
            )

            if email_content in seen_emails:
                duplicate_records += 1
                continue

            seen_emails.add(email_content)

            writer.writerow(row)
            cleaned_records += 1

print("=" * 45)
print("DATASET CLEANING COMPLETE")
print("=" * 45)

print("Original records:", total_records)
print("Duplicates removed:", duplicate_records)
print("Cleaned records:", cleaned_records)
print("Output file:", OUTPUT_FILE)