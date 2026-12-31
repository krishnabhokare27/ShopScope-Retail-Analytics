# Interview preparation — ShopScope

## Explain the project in 45 seconds
"ShopScope is an end-to-end retail customer analytics project. I built a Python pipeline to standardise and validate the source data, handle duplicate records and missing ratings, and create age-group and purchase-history proxy features. I loaded the cleaned data into SQLite and wrote SQL queries for category, demographic, subscription, discount, season and payment analysis. I then built a Streamlit dashboard with filters and downloadable summaries, plus a Power BI-ready export. I also documented the limitations so the business does not confuse descriptive associations with causation."

## Questions to practise

**Why clean column names?** Consistent snake_case names are easier to reference in Python and SQL and reduce accidental naming errors.

**Why median-impute ratings?** Ratings are numeric and can be skewed; the median is less sensitive to extreme values than the mean. The audit records how many values were imputed and the value used.

**Why SQLite?** It makes the project reproducible and portable without a database server. The SQL itself can be adapted to PostgreSQL with minor syntax changes.

**What does the loyalty proxy mean?** It is a rule-based grouping of the `previous_purchases` count. It is not a verified loyalty score, retention rate or CLV metric.

**Why not analyse trends over time?** The dataset has no transaction date. Seasonal labels are categories, not timestamps, so I compare the observed records by season without inferring temporal movement.

**Does a higher average purchase amount for discounted records prove discounts work?** No. The dataset is observational and has no randomised assignment or campaign exposure. A controlled A/B test with conversion and margin outcomes would be needed.

**What would you ask the business to collect next?** Dated transaction IDs, customer IDs, product costs, returns/refunds, promotion exposure, channel/source, inventory and experiment assignment so retention, profitability and causal lift can be evaluated.

## Be honest
Run the pipeline on the original public CSV before quoting real dataset statistics. The included demo dataset is synthetic. Do not claim to have built a `.pbix` unless you actually complete the Power BI guide and save the file.
