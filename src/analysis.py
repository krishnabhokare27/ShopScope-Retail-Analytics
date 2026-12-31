"""Reusable descriptive analytics for ShopScope."""
import pandas as pd


def make_summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {"records": 0, "purchase_amount_sum": 0.0, "avg_purchase": 0.0, "avg_rating": 0.0, "discount_share": 0.0, "subscriber_share": 0.0}
    return {
        "records": int(len(df)),
        "purchase_amount_sum": float(df["purchase_amount_usd"].sum()),
        "avg_purchase": float(df["purchase_amount_usd"].mean()),
        "avg_rating": float(df["review_rating"].mean()),
        "discount_share": float(df["has_discount"].mean()),
        "subscriber_share": float(df["is_subscriber"].mean()),
    }


def grouped_table(df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    return (df.groupby(group_col, dropna=False)
              .agg(customer_records=("customer_id", "count"),
                   observed_purchase_amount_usd=("purchase_amount_usd", "sum"),
                   average_purchase_amount_usd=("purchase_amount_usd", "mean"),
                   average_review_rating=("review_rating", "mean"))
              .reset_index()
              .sort_values("observed_purchase_amount_usd", ascending=False))
