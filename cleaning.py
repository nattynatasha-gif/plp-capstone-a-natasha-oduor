import pandas as pd

# Categories missing from the translation file (found in the audit)
CATEGORY_FIXES = {
    "pc_gamer": "pc_gamer",
    "portateis_cozinha_e_preparadores_de_alimentos":
        "portable_kitchen_and_food_preparers",
}


def clean_data(tables):
    """Clean the Olist tables.

    tables: dict with keys orders, items, customers, products,
            translation, payments, reviews (all DataFrames).
    Returns: (clean_tables dict, cleaning log DataFrame).
    """
    log = []

    def note(table, action, rows, reason):
        log.append({"table": table, "action": action,
                    "rows_affected": int(rows), "reason": reason})

    t = {name: df.copy() for name, df in tables.items()}

    # ---- orders ----
    orders = t["orders"]
    date_cols = ["order_purchase_timestamp", "order_approved_at",
                 "order_delivered_carrier_date",
                 "order_delivered_customer_date",
                 "order_estimated_delivery_date"]
    for c in date_cols:
        orders[c] = pd.to_datetime(orders[c])
    note("orders", "converted 5 date columns to datetime", len(orders),
         "dates were stored as text (consistency)")

    mask = ((orders["order_status"] == "delivered")
            & orders["order_delivered_customer_date"].isna())
    orders["delivery_date_missing"] = mask
    note("orders", "flagged delivered orders with no delivery date",
         mask.sum(), "excluded from delivery-time analysis (completeness)")
    t["orders"] = orders

    # ---- items ----
    items = t["items"]
    items["shipping_limit_date"] = pd.to_datetime(items["shipping_limit_date"])
    note("items", "converted shipping_limit_date to datetime", len(items),
         "date was stored as text (consistency)")
    t["items"] = items

    # ---- customers ----
    customers = t["customers"].drop(columns=["customer_zip_code_prefix"])
    note("customers", "dropped customer_zip_code_prefix", len(customers),
         "location detail not needed; privacy")
    t["customers"] = customers

    # ---- products ----
    products = t["products"].rename(columns={
        "product_name_lenght": "product_name_length",
        "product_description_lenght": "product_description_length"})
    note("products", "fixed misspelled column names", 2,
         "lenght -> length (consistency)")

    cat_map = dict(zip(t["translation"]["product_category_name"],
                       t["translation"]["product_category_name_english"]))
    cat_map.update(CATEGORY_FIXES)
    missing_cat = products["product_category_name"].isna()
    products["category_english"] = products["product_category_name"].map(cat_map)
    products.loc[missing_cat, "category_english"] = "unknown"
    still = products["category_english"].isna()
    products.loc[still, "category_english"] = products.loc[
        still, "product_category_name"]
    note("products", "labelled missing categories as 'unknown'",
         missing_cat.sum(), "keep products so their sales still count")
    note("products", "added missing English category names", 
         products["product_category_name"].isin(CATEGORY_FIXES).sum(),
         "categories absent from translation file (consistency)")
    t["products"] = products

    # ---- payments ----
    payments = t["payments"]
    bad = ((payments["payment_type"] == "not_defined")
           | (payments["payment_installments"] == 0)
           | (payments["payment_value"] <= 0))
    payments["invalid_payment"] = bad
    note("payments", "flagged invalid payments", bad.sum(),
         "not_defined type, zero instalments or value <= 0 (validity)")
    t["payments"] = payments

    # ---- reviews ----
    reviews = t["reviews"].drop(columns=["review_comment_title",
                                         "review_comment_message"])
    note("reviews", "dropped comment title and message", len(reviews),
         "free text may hold personal details; privacy")
    for c in ["review_creation_date", "review_answer_timestamp"]:
        reviews[c] = pd.to_datetime(reviews[c])
    before = len(reviews)
    reviews = (reviews.sort_values("review_answer_timestamp")
                      .drop_duplicates("order_id", keep="last"))
    note("reviews", "kept latest review per order", before - len(reviews),
         "some orders had several reviews (uniqueness)")
    t["reviews"] = reviews

    return t, pd.DataFrame(log)