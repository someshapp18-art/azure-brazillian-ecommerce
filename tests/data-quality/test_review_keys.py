
import csv
from collections import Counter

file_path = "data/raw/olist/olist_order_reviews_dataset.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

review_ids = Counter(row["review_id"] for row in rows)

review_order_pairs = Counter(
    (row["review_id"], row["order_id"])
    for row in rows
)

print("Total review rows:", len(rows))

print(
    "Duplicate review IDs:",
    sum(count > 1 for count in review_ids.values())
)

print(
    "Duplicate review-order pairs:",
    sum(count > 1 for count in review_order_pairs.values())
)

print(
    "Extra duplicate review-order rows:",
    sum(count - 1 for count in review_order_pairs.values() if count > 1)
)
