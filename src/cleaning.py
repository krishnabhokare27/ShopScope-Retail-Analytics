"""Cleaning and feature engineering for ShopScope retail analytics."""
from __future__ import annotations
import re
import pandas as pd


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Convert source headers to lowercase snake_case, preserving meaning."""
    out = df.copy()
    out.columns = [re.sub(r"_+", "_", re.sub(r"[^a-z0-9]+", "_", str(c).strip().lower())).strip("_") for c in out.columns]
    # Normalize the source's currency column to a concise stable name.
    if "purchase_amount_usd" not in out.columns and "purchase_amount" in out.columns:
        out = out.rename(columns={"purchase_amount": "purchase_amount_usd"})
    return out


def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean the customer-shopping dataset and add transparent analysis features.

    Missing review ratings are median-imputed. Rows with invalid core measures
    are removed. Categorical blanks are labelled 'Unknown' rather than silently
    discarded. A customer row represents one observed/latest purchase record;
    derived segments are proxies, not verified retention/CLV measures.
    """
    out = standardize_columns(df)
    required = {
        "customer_id", "age", "gender", "item_purchased", "category",
        "purchase_amount_usd", "location", "season", "review_rating",
        "subscription_status", "discount_applied", "promo_code_used",
        "previous_purchases", "payment_method", "frequency_of_purchases"
    }
    missing_cols = sorted(required - set(out.columns))
    if missing_cols:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing_cols)}")

    before = len(out)
    out = out.drop_duplicates()
    exact_duplicates_removed = before - len(out)

    # The public data is described as one customer/latest-purchase row.
    before_id = len(out)
    out = out.drop_duplicates(subset=["customer_id"], keep="first")
    duplicate_customer_ids_removed = before_id - len(out)

    for col in ["customer_id", "age", "purchase_amount_usd", "previous_purchases", "review_rating"]:
        out[col] = pd.to_numeric(out[col], errors="coerce")

    # Mark invalid review ratings missing before imputation.
    out.loc[~out["review_rating"].between(1, 5), "review_rating"] = pd.NA
    invalid_core = out["customer_id"].isna() | out["age"].isna() | out["purchase_amount_usd"].isna()
    invalid_core |= out["age"].lt(0) | out["purchase_amount_usd"].lt(0)
    invalid_core_removed = int(invalid_core.sum())
    out = out.loc[~invalid_core].copy()

    rating_missing_before = int(out["review_rating"].isna().sum())
    rating_median = float(out["review_rating"].median()) if out["review_rating"].notna().any() else 0.0
    out["review_rating"] = out["review_rating"].fillna(rating_median)

    text_cols = out.select_dtypes(include="object").columns
    for col in text_cols:
        out[col] = out[col].astype("string").str.strip()
        out[col] = out[col].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})
    for col in text_cols:
        out[col] = out[col].fillna("Unknown")

    # Consistent yes/no flags, keeping source labels intact in the original fields.
    out["has_discount"] = out["discount_applied"].str.lower().eq("yes").astype(int)
    out["has_promo_code"] = out["promo_code_used"].str.lower().eq("yes").astype(int)
    out["is_subscriber"] = out["subscription_status"].str.lower().eq("yes").astype(int)

    out["age_group"] = pd.cut(
        out["age"], bins=[-0.001, 24, 34, 44, 54, float("inf")],
        labels=["18-24", "25-34", "35-44", "45-54", "55+"]
    ).astype("string")
    out["loyalty_proxy"] = pd.cut(
        out["previous_purchases"], bins=[-0.001, 5, 20, 40, float("inf")],
        labels=["New / low history", "Developing", "Established", "Frequent"]
    ).astype("string")
    out["purchase_amount_usd"] = out["purchase_amount_usd"].round(2)
    out["review_rating"] = out["review_rating"].round(2)
    out = out.sort_values("customer_id").reset_index(drop=True)

    audit = {
        "rows_in_source": int(before),
        "exact_duplicate_rows_removed": int(exact_duplicates_removed),
        "duplicate_customer_ids_removed": int(duplicate_customer_ids_removed),
        "invalid_core_rows_removed": int(invalid_core_removed),
        "missing_ratings_imputed": int(rating_missing_before),
        "rating_imputation_value": round(rating_median, 3),
        "rows_after_cleaning": int(len(out)),
        "columns_after_feature_engineering": int(len(out.columns)),
    }
    return out, audit
