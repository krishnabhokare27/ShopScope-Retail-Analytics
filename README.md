# ShopScope — Retail Customer Behaviour Analytics

**End-to-end portfolio project | Python • SQL • Streamlit • Power BI-ready exports**

ShopScope turns a retail customer-shopping dataset into a reusable analytics workflow: data validation, cleaning, feature engineering, SQL analysis, an interactive dashboard, and a concise business report.

> **Important:** The repository includes a clearly labelled synthetic demo file so the project runs without a download. For portfolio use, download the public source dataset and rerun the pipeline. Do not present results from the synthetic demo as findings from real customers.

## 1. Business problem

A retail business wants to understand customer shopping patterns across product categories, age groups, seasons, subscription status, discounts, payment preferences and prior-purchase history. The goal is to identify useful descriptive patterns and propose measurable actions for merchandising, customer engagement and customer experience.

## 2. Project workflow

1. **Data ingestion:** load the public CSV or the included synthetic demo dataset.
2. **Python / pandas:** standardise column names, remove duplicate rows and customer IDs, validate numeric fields, impute missing ratings with the median and create age/history segments.
3. **SQL / SQLite:** answer category, age-group, subscriber, discount, season, payment and shipping questions. Includes a window-function example.
4. **Dashboard / Streamlit:** explore the data with filters and interactive charts; download filtered records and KPI summaries.
5. **Reporting:** create a reproducible Markdown report and data-quality audit.
6. **Portfolio handoff:** Power BI-ready cleaned CSV, DAX measures, data dictionary, GitHub documentation and presentation outline.

## 3. Quick start (Windows)

Open Command Prompt or PowerShell in this project folder.

```bash
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py run_pipeline.py
streamlit run app.py
```

The initial pipeline run uses `data/demo/demo_customer_shopping_behavior.csv` (synthetic demo rows).

### Download the public source data

```bash
py download_dataset.py
py run_pipeline.py
streamlit run app.py
```

The downloader saves the original CSV to `data/raw/customer_shopping_behavior.csv`. When that file exists, the pipeline automatically uses it instead of the demo file. The dashboard will show an official-data-loaded notice after the pipeline has been run.

## 4. SQL analysis

The pipeline creates `data/processed/customer_behavior.db` with a table called `customer_behavior`. Open it in DB Browser for SQLite or DBeaver and run `sql/analysis_queries.sql`.

The SQL file contains 10 questions, including a CTE + `ROW_NUMBER()` window-function query to rank products inside each category.

## 5. Dashboard preview

Run `streamlit run app.py`. Dashboard filters include category, season, gender, subscription and age group. Charts show category-level observed purchase amount, average purchase by season and age group, payment mix, discount comparison and a prior-purchase-count proxy segment.

## 6. Power BI / Tableau handoff

Import `data/processed/customer_behavior_clean.csv` into Power BI or Tableau. The `powerbi/` folder contains suggested DAX measures and a dashboard layout guide. This repository does **not** contain a `.pbix` file; build and save the dashboard in Power BI Desktop if you choose to use it.

## 7. Optional Google BigQuery extension

Because BigQuery is already listed in your resume, the `bigquery/` folder includes a table schema and Standard SQL analysis queries. Use these after loading the cleaned CSV into your own BigQuery dataset. The main project uses SQLite locally and does not require Google Cloud credentials. Never commit service-account keys.

## 8. Outputs

After `py run_pipeline.py`:

- `data/processed/customer_behavior_clean.csv` — clean, feature-engineered dataset
- `data/processed/customer_behavior.db` — SQLite database
- `data/processed/data_quality_audit.json` — before/after cleaning counts
- `data/processed/category_summary.csv`, `season_summary.csv`, `loyalty_summary.csv`
- `reports/analysis_report.md` — data-derived report for the dataset selected by the pipeline

## 9. Tests

```bash
py -m pytest -q
```

## 10. Data source and attribution

The project follows the workflow shown in [Amlan Mohanty's end-to-end data analytics tutorial](https://www.youtube.com/watch?v=5PrZvPeUw60). The public customer-shopping CSV is downloaded from the tutorial author's [GitHub repository](https://github.com/amlanmohanty1/customer-trends-data-analysis-SQL-Python-PowerBI) (file: `customer_shopping_behavior.csv`). Please retain attribution to the dataset source and check the source repository's current terms before redistributing its data. The included demo CSV is synthetic and was generated for this project.

## 11. Analytical limitations (important in interviews)

- The source is a cross-sectional snapshot with one customer/latest-purchase record per row; it is not a dated transaction fact table.
- No date/time field means no month-over-month, year-over-year or seasonality-over-time analysis.
- No cost or margin field means purchase amount is not profit.
- No campaign exposure or experiment assignment means discount differences do not prove causal lift.
- A prior-purchase count is not enough to compute true retention, churn or customer lifetime value.

These limitations are part of the analysis, not something to hide. A strong analyst states what the data can and cannot support.

## Suggested resume entry (use after running on the public CSV)

**ShopScope — Retail Customer Behaviour Analytics | Python, SQL, Streamlit**
- Built an end-to-end analytics workflow to clean and explore retail customer-shopping data using Python and pandas, with feature engineering and data-quality checks.
- Wrote SQL analyses using aggregations, CTEs and window functions to compare category, age-group, subscription, discount and payment patterns.
- Developed an interactive Streamlit dashboard with filters, KPIs and downloadable analysis outputs; prepared Power BI-ready data exports and DAX measures.

Only list Power BI as a hands-on skill after you have built and saved a dashboard in Power BI Desktop. Be prepared to explain every metric and limitation above.
