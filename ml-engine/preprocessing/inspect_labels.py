import csv
from pathlib import Path

csv.field_size_limit(10 * 1024 * 1024)

folder = Path(__file__).resolve().parents[1] / "datasets" / "raw"

for file in folder.glob("*.csv"):
    print(f"\nDataset: {file.name}")

    with open(file, "r", encoding="utf-8-sig",
              errors="replace", newline="") as f:

        reader = csv.DictReader(f)

        print("Columns:", reader.fieldnames)

        for row in reader:
            if row.get("label") in ("0", "1"):
                print("Label:", row["label"])
                print("Subject:", str(row.get("subject", ""))[:100])
                print("Body:", str(row.get("body", ""))[:150])
                break