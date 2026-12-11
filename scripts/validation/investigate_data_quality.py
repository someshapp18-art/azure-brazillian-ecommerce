import csv
import os
from collections import defaultdict

FOLDER = "data/raw/olist"


def read_csv(filename):
    path = os.path.join(FOLDER, filename)

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


# Load required datasets
reviews = read_csv("olist_order_reviews_dataset.csv")
customers = read_csv("olist_customers_dataset.csv")
sellers = read_csv("olist_sellers_dataset.csv")
geo = read_csv("olist_geolocation_dataset.csv")
products = read_csv("olist_products_dataset.csv")
translations = read_csv("product_category_name_translation.csv")


# 1. Duplicate review investigation
print("\n===== DUPLICATE REVIEWS =====")

review_groups = defaultdict(list)

for row in reviews:
    review_groups[row["review_id"]].append(row)

duplicates = {
    key: rows
    for key, rows in review_groups.items()
    if key and len(rows) > 1
}

print("Total review rows:", len(reviews))
print("Duplicate review ID groups:", len(duplicates))

for review_id, rows in list(duplicates.items())[:10]:
    print("\nReview ID:", review_id)

    for row in rows:
        print("Order:", row["order_id"],
              "Score:", row["review_score"])


# 2. Customer ZIP investigation
print("\n===== CUSTOMER ZIP INVESTIGATION =====")

geo_zips = {
    r["geolocation_zip_code_prefix"]
    for r in geo
    if r["geolocation_zip_code_prefix"].strip()
}

customer_zips = {
    r["customer_zip_code_prefix"]
    for r in customers
    if r["customer_zip_code_prefix"].strip()
}

print("Unmatched distinct ZIP prefixes:",
      len(customer_zips - geo_zips))

print("Blank customer ZIP rows:",
      sum(not r["customer_zip_code_prefix"].strip()
          for r in customers))


# 3. Seller ZIP investigation
print("\n===== SELLER ZIP INVESTIGATION =====")

seller_zips = {
    r["seller_zip_code_prefix"]
    for r in sellers
    if r["seller_zip_code_prefix"].strip()
}

print("Unmatched distinct ZIP prefixes:",
      len(seller_zips - geo_zips))

print("Blank seller ZIP rows:",
      sum(not r["seller_zip_code_prefix"].strip()
          for r in sellers))


# 4. Product category investigation
print("\n===== PRODUCT CATEGORY INVESTIGATION =====")

translated = {
    r["product_category_name"]
    for r in translations
    if r["product_category_name"].strip()
}

product_categories = {
    r["product_category_name"]
    for r in products
    if r["product_category_name"].strip()
}

print("Unmatched category names:",
      sorted(product_categories - translated))

print("Blank product category rows:",
      sum(not r["product_category_name"].strip()
          for r in products))


print("\nDATA QUALITY INVESTIGATION COMPLETED")
