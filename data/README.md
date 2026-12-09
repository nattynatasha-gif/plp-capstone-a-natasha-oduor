# Data

## Source
- Dataset: Brazilian E-Commerce Public Dataset by Olist
- Link: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- Licence: CC BY-NC-SA 4.0 (as shown on the Kaggle dataset page)
- Date accessed: 6 December 2026

## How to get the data
The raw files are 126 MB, so they are not stored in this repository.
1. Download the dataset zip from the Kaggle link above.
2. Extract it and put the CSV files in a folder called `data/raw/`.
3. Run the notebooks in order (`01_cleaning.ipynb` first, which builds
   `data/olist.db`).

Files used: orders, order_items, customers, products, order_payments,
order_reviews, product_category_name_translation. Geolocation and sellers
were downloaded but not used.

The repository includes `reports/dashboard_data.csv`, an aggregated export
for the dashboard. It holds monthly, state and category totals, not
customer-level records.

## Table grain
- orders: one row per order
- order_items: one row per item in an order
- customers: one row per customer ID
- products: one row per product
- order_payments: one row per payment per order
- order_reviews: one row per review (one kept per order after cleaning)

## Ethics and Privacy Statement
Personal or sensitive fields:
- customer_id and customer_unique_id (identifiers)
- customer zip code prefix, city and state (location)
- review comment title and message (free text that may contain personal
  details)

What was removed or pseudonymised:
- Olist already anonymised customer identifiers before release.
- Review comment title and message were dropped in cleaning.
- The zip code prefix was dropped in cleaning. City is not used in any
  output. State is used only as an aggregate grouping.

How published outputs avoid identifying individuals:
- All charts, tables, the dashboard and the Excel summary show aggregated
  figures only (by state, category, month or segment).
- No customer-level rows are published.
- Raw data and the SQLite database are not stored in this repository.
