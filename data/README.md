# Data

## Source
- Dataset: Brazilian E-Commerce Public Dataset by Olist
- Link: https://www.kaggle.com/search?q=Olist
- Licence: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce?resource=download&select=olist_sellers_dataset.csv
- Date accessed: 6 December 2026

## How to get the data
The raw files are 126 MB, so they are not stored in this repo.
1. Download the dataset zip from the Kaggle link above.
2. Extract it and put the CSV files in a folder called data/raw/.
3. Run the notebooks in order.

The repository includes `data/dashboard_data.csv`, an aggregated export for the dashboard. It contains monthly, state and category-level metrics, not customer-level records.

Files used: orders, order_items, customers, products,
order_payments, order_reviews, product_category_name_translation.
Geolocation and sellers were not used.

## Table grain
- orders: one row per order
- order_items: one row per item in an order
- customers: one row per customer ID
- products: one row per product
- order_payments: one row per payment per order
- order_reviews: one row per review

## Ethics and Privacy Statement
Personal or sensitive fields:
- customer_id and customer_unique_id (identifiers)
- customer zip code prefix, city and state (location)
- review comment title and message (free text that may contain personal details)

What was removed or pseudonymised:
- Olist already anonymised customer identifiers before release.
- Review comment text columns were dropped and not used.
- Zip code prefixes were not used in the analysis.

How published outputs avoid identifying individuals:
- All charts, tables, the dashboard and the Excel summary show
  aggregated figures only (by state, category, month or segment).
- No customer-level rows are published.
- Raw data is not stored in this repository.
