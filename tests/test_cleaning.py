import pandas as pd
from src.cleaning import clean_data


def sample_frame():
    return pd.DataFrame({
        "Customer ID":[1,2,2], "Age":[23,35,35], "Gender":["F","M","M"],
        "Item Purchased":["Hat","Shoes","Shoes"], "Category":["Accessories","Footwear","Footwear"],
        "Purchase Amount (USD)":[50,80,80], "Location":["A","B","B"], "Size":["M","L","L"],
        "Color":["Black","Blue","Blue"], "Season":["Winter","Spring","Spring"],
        "Review Rating":[None,4.5,4.5], "Subscription Status":["No","Yes","Yes"],
        "Shipping Type":["Standard","Express","Express"], "Discount Applied":["No","Yes","Yes"],
        "Promo Code Used":["No","Yes","Yes"], "Previous Purchases":[2,18,18],
        "Payment Method":["Cash","Card","Card"], "Frequency of Purchases":["Monthly","Weekly","Weekly"]
    })


def test_cleaning_removes_duplicate_customer_and_adds_features():
    clean, audit = clean_data(sample_frame())
    assert len(clean) == 2
    assert "age_group" in clean.columns
    assert "loyalty_proxy" in clean.columns
    assert clean["review_rating"].isna().sum() == 0
    assert audit["exact_duplicate_rows_removed"] == 1


def test_flags_are_binary():
    clean, _ = clean_data(sample_frame())
    assert set(clean["has_discount"].unique()).issubset({0,1})
    assert set(clean["is_subscriber"].unique()).issubset({0,1})
