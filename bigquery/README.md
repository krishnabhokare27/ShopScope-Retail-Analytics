# Optional Google BigQuery extension

This extension is included because Google BigQuery appears in the skills section of the resume. It is optional; the main project works locally with SQLite.

1. In Google Cloud Console, open BigQuery and create a dataset.
2. Run the local pipeline: `python download_dataset.py` then `python run_pipeline.py`.
3. In BigQuery, create a table from `data/processed/customer_behavior_clean.csv` using autodetect, or use the schema in `01_create_customer_behavior_table.sql`.
4. Replace `your-project.your_dataset` in `02_analytics_queries.sql` with your actual table path.
5. Run the BigQuery queries and compare the output with the local SQLite results.

Do not put service-account keys or passwords into this repository. The SQL files are examples; they do not create a cloud connection automatically.
