-- Replace `your-project.your_dataset` with your own BigQuery project and dataset.
-- Import data/processed/customer_behavior_clean.csv first, or create an empty table below.
CREATE OR REPLACE TABLE `your-project.your_dataset.customer_behavior` (
  customer_id INT64,
  age INT64,
  gender STRING,
  item_purchased STRING,
  category STRING,
  purchase_amount_usd NUMERIC,
  location STRING,
  size STRING,
  color STRING,
  season STRING,
  review_rating NUMERIC,
  subscription_status STRING,
  shipping_type STRING,
  discount_applied STRING,
  promo_code_used STRING,
  previous_purchases INT64,
  payment_method STRING,
  frequency_of_purchases STRING,
  has_discount INT64,
  has_promo_code INT64,
  is_subscriber INT64,
  age_group STRING,
  loyalty_proxy STRING
);
