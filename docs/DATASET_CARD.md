# Dataset card

## Dataset
Customer Shopping Behaviour / Shopping Trends CSV from the public repository linked in the project README.

## Source
[Original tutorial video](https://www.youtube.com/watch?v=5PrZvPeUw60) and [author's GitHub repository](https://github.com/amlanmohanty1/customer-trends-data-analysis-SQL-Python-PowerBI). Download with `python download_dataset.py`.

## Record structure
The public file contains a customer ID, age, gender, product purchased, category, purchase amount (USD), US state/location, size, color, season, review rating, subscription status, shipping type, discount and promo-code flags, previous-purchase count, payment method and purchase-frequency label.

## Unit of analysis
One customer/latest-purchase record per row, as described in the tutorial. It is not a multi-period transaction ledger.

## Demo data
`data/demo/demo_customer_shopping_behavior.csv` contains synthetic rows created for software testing and interface preview. These are not observations from the original dataset and must never be presented as real customer findings.

## Known limitations
No timestamp, product cost, profit, returns, customer contact, marketing impressions, campaign exposure or experiment assignment. As a result, this data does not support time-series, profit, true retention, churn, CLV or causal campaign-effect conclusions.

## Preprocessing choices
- Standardise headers into snake_case.
- Remove exact duplicate rows and duplicate customer IDs (retain first occurrence).
- Convert numeric fields and remove records missing core identifiers/age/purchase amount or with negative age/purchase amount.
- Replace missing/out-of-range review ratings with the median rating.
- Label missing categories as `Unknown`.
- Add age group, prior-purchase-count proxy, and binary discount/promo/subscriber flags.
