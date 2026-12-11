import csv
import os

DATA_FOLDER = "data/raw/olist"


def read_csv(file_name):
    path = os.path.join(DATA_FOLDER, file_name)

    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def get_unique_values(rows, column):
    return {
        row[column]
        for row in rows
        if row.get(column)
    }


def count_unmatched(child_rows, child_column, parent_values):
    return sum(
        1 for row in child_rows
        if row.get(child_column)
        and row[child_column] not in parent_values
    )


# Read source datasets
customers = read_csv("olist_customers_dataset.csv")
orders = read_csv("olist_orders_dataset.csv")
items = read_csv("olist_order_items_dataset.csv")
payments = read_csv("olist_order_payments_dataset.csv")
reviews = read_csv("olist_order_reviews_dataset.csv")
products = read_csv("olist_products_dataset.csv")
sellers = read_csv("olist_sellers_dataset.csv")
geolocation = read_csv("olist_geolocation_dataset.csv")
categories = read_csv("product_category_name_translation.csv")


# Build parent key collections
customer_ids = get_unique_values(customers, "customer_id")
order_ids = get_unique_values(orders, "order_id")
product_ids = get_unique_values(products, "product_id")
seller_ids = get_unique_values(sellers, "seller_id")
geo_zip_codes = get_unique_values(
    geolocation, "geolocation_zip_code_prefix"
)
category_names = get_unique_values(
    categories, "product_category_name"
)


print("\n========== PRIMARY KEY CHECKS ==========")

for name, rows, column in [
    ("Customers", customers, "customer_id"),
    ("Orders", orders, "order_id"),
    ("Products", products, "product_id"),
    ("Sellers", sellers, "seller_id"),
    ("Reviews", reviews, "review_id")
]:
    values = [row[column] for row in rows if row.get(column)]
    duplicates = len(values) - len(set(values))

    print(f"{name} duplicate {column}: {duplicates}")


print("\n========== FOREIGN KEY CHECKS ==========")

checks = [
    ("Orders -> Customers", orders, "customer_id", customer_ids),
    ("Items -> Orders", items, "order_id", order_ids),
    ("Items -> Products", items, "product_id", product_ids),
    ("Items -> Sellers", items, "seller_id", seller_ids),
    ("Payments -> Orders", payments, "order_id", order_ids),
    ("Reviews -> Orders", reviews, "order_id", order_ids),
    (
        "Customers -> Geolocation",
        customers,
        "customer_zip_code_prefix",
        geo_zip_codes
    ),
    (
        "Sellers -> Geolocation",
        sellers,
        "seller_zip_code_prefix",
        geo_zip_codes
    ),
    (
        "Products -> Category Translation",
        products,
        "product_category_name",
        category_names
    )
]

for relationship, child_rows, column, parent_values in checks:
    unmatched = count_unmatched(
        child_rows, column, parent_values
    )

    print(f"{relationship}: {unmatched} unmatched rows")


print("\nRelationship validation completed.")
