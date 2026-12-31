"""Run cleaning, feature engineering, SQLite loading and report generation."""
from pathlib import Path
import json, sqlite3
import pandas as pd
from src.cleaning import clean_data
from src.analysis import make_summary, grouped_table

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data/raw/customer_shopping_behavior.csv"
DEMO = ROOT / "data/demo/demo_customer_shopping_behavior.csv"
OUT = ROOT / "data/processed"
REPORTS = ROOT / "reports"


def main():
    source = RAW if RAW.exists() else DEMO
    is_demo = source == DEMO
    raw = pd.read_csv(source, encoding="utf-8-sig")
    clean, audit = clean_data(raw)
    OUT.mkdir(parents=True, exist_ok=True); REPORTS.mkdir(parents=True, exist_ok=True)
    clean_path = OUT / "customer_behavior_clean.csv"
    clean.to_csv(clean_path, index=False)
    db_path = OUT / "customer_behavior.db"
    with sqlite3.connect(db_path) as conn:
        clean.to_sql("customer_behavior", conn, if_exists="replace", index=False)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_category ON customer_behavior(category)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_age_group ON customer_behavior(age_group)")
        conn.commit()
        category = pd.read_sql_query("""
            SELECT category, COUNT(*) AS customer_records,
                   ROUND(SUM(purchase_amount_usd),2) AS observed_purchase_amount_usd,
                   ROUND(AVG(purchase_amount_usd),2) AS avg_purchase_amount_usd
            FROM customer_behavior GROUP BY category ORDER BY observed_purchase_amount_usd DESC
        """, conn)
        season = pd.read_sql_query("""
            SELECT season, COUNT(*) AS customer_records,
                   ROUND(AVG(purchase_amount_usd),2) AS avg_purchase_amount_usd,
                   ROUND(AVG(review_rating),2) AS avg_review_rating
            FROM customer_behavior GROUP BY season ORDER BY avg_purchase_amount_usd DESC
        """, conn)
        loyalty = pd.read_sql_query("""
            SELECT loyalty_proxy, COUNT(*) AS customer_records,
                   ROUND(AVG(purchase_amount_usd),2) AS avg_purchase_amount_usd,
                   ROUND(AVG(review_rating),2) AS avg_review_rating
            FROM customer_behavior GROUP BY loyalty_proxy ORDER BY customer_records DESC
        """, conn)
    summary = make_summary(clean)
    (OUT / "data_quality_audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
    category.to_csv(OUT / "category_summary.csv", index=False)
    season.to_csv(OUT / "season_summary.csv", index=False)
    loyalty.to_csv(OUT / "loyalty_summary.csv", index=False)

    top_category = category.iloc[0].to_dict() if not category.empty else {}
    top_season = season.sort_values("avg_purchase_amount_usd", ascending=False).iloc[0].to_dict() if not season.empty else {}
    top_loyalty = loyalty.sort_values("avg_purchase_amount_usd", ascending=False).iloc[0].to_dict() if not loyalty.empty else {}
    source_label = "SYNTHETIC DEMO DATA — replace with the official public CSV before presenting findings" if is_demo else "Public customer-shopping CSV downloaded from the tutorial author's repository"
    report = f"""# ShopScope — Retail Customer Behaviour Analysis\n\n> **Data mode:** {source_label}.\n> This is descriptive analysis of one observed/latest-purchase row per customer. The summed purchase amount is an observed-record total, not lifetime revenue.\n\n## Executive summary\n\n- Customer purchase records analysed: **{summary['records']:,}**\n- Sum of observed purchase amounts: **${summary['purchase_amount_sum']:,.2f}**\n- Average purchase amount per record: **${summary['avg_purchase']:,.2f}**\n- Average review rating: **{summary['avg_rating']:.2f}/5**\n- Records with discount applied: **{summary['discount_share']:.1%}**\n- Subscriber share: **{summary['subscriber_share']:.1%}**\n\n## Data quality actions\n\n- Exact duplicate rows removed: {audit['exact_duplicate_rows_removed']}\n- Duplicate customer IDs removed: {audit['duplicate_customer_ids_removed']}\n- Rows removed for invalid core values: {audit['invalid_core_rows_removed']}\n- Missing/invalid review ratings median-imputed: {audit['missing_ratings_imputed']} (imputation value: {audit['rating_imputation_value']})\n- Final rows: {audit['rows_after_cleaning']}\n\n## Group-level observations\n\n- Highest observed purchase-amount category: **{top_category.get('category','N/A')}** (sum ${top_category.get('observed_purchase_amount_usd',0):,.2f}).\n- Season with the highest average purchase amount: **{top_season.get('season','N/A')}** (${top_season.get('avg_purchase_amount_usd',0):,.2f} average).\n- Loyalty-proxy group with the highest average purchase amount: **{top_loyalty.get('loyalty_proxy','N/A')}** (${top_loyalty.get('avg_purchase_amount_usd',0):,.2f} average).\n\nThese are descriptive patterns, not evidence that the category, season, or loyalty proxy caused higher spending.\n\n## Business questions answered\n\n1. Which product categories contribute the largest observed purchase amount?\n2. How do average purchase amounts vary by season and age group?\n3. How do subscriber and non-subscriber records compare?\n4. What payment methods and shipping preferences are most common?\n5. How do discount usage and prior-purchase-count segments vary?\n\n## Recommendations to validate\n\n1. Review category-level assortment and inventory using category mix, not amount alone.\n2. Test segment-specific messaging; evaluate conversion and margin with experiment data before scaling.\n3. Investigate low-rated product groups and shipping options using customer feedback and delivery SLAs.\n4. Track repeat behaviour using dated transaction-level data before making retention or customer-lifetime-value claims.\n\n## Limitations\n\nThe source has no transaction date, cost/margin, return, impression, or campaign-exposure fields. One row per customer cannot establish time trends, causality, actual repeat-purchase rate, or customer lifetime value. `previous_purchases` is used only as a historical-count proxy.\n\n## Reproducibility\n\n- Cleaned data: `data/processed/customer_behavior_clean.csv`\n- SQLite database: `data/processed/customer_behavior.db`\n- SQL: `sql/analysis_queries.sql`\n- Dashboard: `streamlit run app.py`\n"""
    (REPORTS / "analysis_report.md").write_text(report, encoding="utf-8")
    print(f"Source used: {source.relative_to(ROOT)} ({'demo' if is_demo else 'official dataset'})")
    print(f"Cleaned records: {len(clean):,}")
    print(f"Average purchase amount: ${summary['avg_purchase']:.2f}")
    print(f"Wrote: {clean_path.relative_to(ROOT)}")
    print(f"Wrote: {(REPORTS / 'analysis_report.md').relative_to(ROOT)}")
    if is_demo:
        print("NOTE: This run used synthetic demo data. Run `python download_dataset.py` and rerun the pipeline for portfolio findings.")

if __name__ == "__main__":
    main()
