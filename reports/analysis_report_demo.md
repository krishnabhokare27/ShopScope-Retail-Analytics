# ShopScope — Retail Customer Behaviour Analysis

> **Data mode:** SYNTHETIC DEMO DATA — replace with the official public CSV before presenting findings.
> This is descriptive analysis of one observed/latest-purchase row per customer. The summed purchase amount is an observed-record total, not lifetime revenue.

## Executive summary

- Customer purchase records analysed: **600**
- Sum of observed purchase amounts: **$36,703.00**
- Average purchase amount per record: **$61.17**
- Average review rating: **3.89/5**
- Records with discount applied: **41.5%**
- Subscriber share: **38.7%**

## Data quality actions

- Exact duplicate rows removed: 0
- Duplicate customer IDs removed: 0
- Rows removed for invalid core values: 0
- Missing/invalid review ratings median-imputed: 18 (imputation value: 3.9)
- Final rows: 600

## Group-level observations

- Highest observed purchase-amount category: **Clothing** (sum $16,387.00).
- Season with the highest average purchase amount: **Summer** ($63.41 average).
- Loyalty-proxy group with the highest average purchase amount: **Established** ($61.82 average).

These are descriptive patterns, not evidence that the category, season, or loyalty proxy caused higher spending.

## Business questions answered

1. Which product categories contribute the largest observed purchase amount?
2. How do average purchase amounts vary by season and age group?
3. How do subscriber and non-subscriber records compare?
4. What payment methods and shipping preferences are most common?
5. How do discount usage and prior-purchase-count segments vary?

## Recommendations to validate

1. Review category-level assortment and inventory using category mix, not amount alone.
2. Test segment-specific messaging; evaluate conversion and margin with experiment data before scaling.
3. Investigate low-rated product groups and shipping options using customer feedback and delivery SLAs.
4. Track repeat behaviour using dated transaction-level data before making retention or customer-lifetime-value claims.

## Limitations

The source has no transaction date, cost/margin, return, impression, or campaign-exposure fields. One row per customer cannot establish time trends, causality, actual repeat-purchase rate, or customer lifetime value. `previous_purchases` is used only as a historical-count proxy.

## Reproducibility

- Cleaned data: `data/processed/customer_behavior_clean.csv`
- SQLite database: `data/processed/customer_behavior.db`
- SQL: `sql/analysis_queries.sql`
- Dashboard: `streamlit run app.py`
