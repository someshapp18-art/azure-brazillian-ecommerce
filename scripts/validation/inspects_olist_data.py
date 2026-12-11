import csv
import os

DATA_FOLDER = "data/raw/olist"

for file_name in sorted(os.listdir(DATA_FOLDER)):

    if not file_name.endswith(".csv"):
        continue

    file_path = os.path.join(DATA_FOLDER, file_name)

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames

        row_count = 0
        null_counts = {column: 0 for column in columns}

        for row in reader:
            row_count += 1

            for column in columns:
                if row[column] is None or row[column].strip() == "":
                    null_counts[column] += 1

    print("\nFILE:", file_name)
    print("ROWS:", row_count)
    print("COLUMNS:", len(columns))
    print("COLUMN NAMES:", columns)
    print("EMPTY VALUES:", null_counts)
