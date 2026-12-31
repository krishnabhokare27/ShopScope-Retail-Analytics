# Power BI dashboard guide

1. Run `python download_dataset.py` and `python run_pipeline.py`.
2. Open Power BI Desktop → Get Data → Text/CSV → select `data/processed/customer_behavior_clean.csv`.
3. Confirm data types: IDs as Whole Number, amounts as Decimal/Currency, rating as Decimal, flags as Whole Number, categories as Text.
4. Create the measures in `measures.dax` (table name assumed to be `customer_behavior`).
5. Suggested one-page layout:
   - KPI cards: Customer Records, Observed Purchase Amount, Average Purchase, Average Rating, Discount Usage %.
   - Bar chart: Observed Purchase Amount by Category.
   - Column chart: Average Purchase Amount by Age Group.
   - Clustered column: Average Purchase Amount by Season.
   - Donut: Payment Method distribution.
   - Bar: Customer Records by Loyalty Proxy.
   - Slicers: Category, Season, Gender, Subscription Status.
6. Add a note to the report: observed amount is not profit/lifetime revenue and the data has no date field.
7. Save as `powerbi/ShopScope_Dashboard.pbix` and add it to your GitHub repo only after building it yourself.

This project contains a Power BI handoff guide and measures, not a prebuilt `.pbix` file.
