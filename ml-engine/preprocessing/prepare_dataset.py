import csv
from pathlib import Path

# Allow large email bodies
csv.field_size_limit(10 * 1024 * 1024)

# Project directories
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "datasets" / "raw"
OUTPUT_DIR = BASE_DIR / "datasets" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Original datasets to combine
DATASETS = [
    "CEAS_08.csv",
    "Enron.csv",
    "Ling.csv",
    "Nazario.csv",
    "Nigerian_Fraud.csv",
    "SpamAssasin.csv"
]

# Standard output columns
OUTPUT_COLUMNS = [
    "sender",
    "receiver",
    "date",
    "subject",
    "body",
    "label",
    "source_dataset"
]

output_file = OUTPUT_DIR / "combined_emails.csv"

total_records = 0
skipped_records = 0

with open(output_file, "w", encoding="utf-8", newline="") as output:
    writer = csv.DictWriter(output, fieldnames=OUTPUT_COLUMNS)
    writer.writeheader()

    for filename in DATASETS:

        file_path = RAW_DIR / filename

        print(f"\nProcessing: {filename}")

        dataset_count = 0

        with open(
            file_path,
            "r",
            encoding="utf-8-sig",
            errors="replace",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                label = str(row.get("label", "")).strip()

                if label not in ("0", "1"):
                    skipped_records += 1
                    continue

                subject = str(row.get("subject") or "").strip()
                body = str(row.get("body") or "").strip()

                if not subject and not body:
                    skipped_records += 1
                    continue

                record = {
                    "sender": row.get("sender") or "",
                    "receiver": row.get("receiver") or "",
                    "date": row.get("date") or "",
                    "subject": subject,
                    "body": body,
                    "label": label,
                    "source_dataset": filename
                }

                writer.writerow(record)

                dataset_count += 1
                total_records += 1

        print(f"Records added: {dataset_count}")

print("\n" + "=" * 40)
print("DATASET PREPARATION COMPLETE")
print("=" * 40)
print(f"Total records: {total_records}")
print(f"Skipped records: {skipped_records}")
print(f"Output file: {output_file}")