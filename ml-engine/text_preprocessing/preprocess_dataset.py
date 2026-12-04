import csv
from pathlib import Path
from clean_text import clean_text

csv.field_size_limit(10 * 1024 * 1024)

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "datasets" / "processed" / "cleaned_emails.csv"
OUTPUT_FILE = BASE_DIR / "datasets" / "processed" / "preprocessed_emails.csv"

total_records = 0

with open(INPUT_FILE, "r", encoding="utf-8", newline="") as infile:
    reader = csv.DictReader(infile)

    fieldnames = reader.fieldnames + ["text"]

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            subject = clean_text(row["subject"])
            body = clean_text(row["body"])

            row["text"] = (subject + " " + body).strip()

            writer.writerow(row)
            total_records += 1

print("=" * 40)
print("TEXT PREPROCESSING COMPLETE")
print("=" * 40)
print("Processed records:", total_records)
print("Output file:", OUTPUT_FILE)