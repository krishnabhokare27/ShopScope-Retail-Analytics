-- Replace `your-project.your_dataset.customer_behavior` with your table name.

-- 1. Category contribution
SELECT category, COUNT(*) AS customer_records,
       ROUND(SUM(purchase_amount_usd), 2) AS observed_purchase_amount_usd,
       ROUND(AVG(purchase_amount_usd), 2) AS average_purchase_amount_usd
FROM `your-project.your_dataset.customer_behavior`
GROUP BY category
ORDER BY observed_purchase_amount_usd DESC;

-- 2. Age-group comparisons
SELECT age_group, COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS average_purchase_amount_usd,
       ROUND(AVG(review_rating), 2) AS average_review_rating
FROM `your-project.your_dataset.customer_behavior`
GROUP BY age_group
ORDER BY age_group;

-- 3. Subscriber comparison
SELECT subscription_status, COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS average_purchase_amount_usd,
       ROUND(AVG(previous_purchases), 2) AS average_previous_purchases
FROM `your-project.your_dataset.customer_behavior`
GROUP BY subscription_status;

-- 4. Discount association (not a causal estimate)
SELECT discount_applied, COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS average_purchase_amount_usd,
       ROUND(AVG(review_rating), 2) AS average_review_rating
FROM `your-project.your_dataset.customer_behavior`
GROUP BY discount_applied;

-- 5. Product ranking within category
WITH item_rank AS (
  SELECT category, item_purchased, COUNT(*) AS customer_records,
         AVG(purchase_amount_usd) AS average_purchase_amount_usd,
         ROW_NUMBER() OVER (
           PARTITION BY category ORDER BY COUNT(*) DESC, AVG(purchase_amount_usd) DESC
         ) AS rank_in_category
  FROM `your-project.your_dataset.customer_behavior`
  GROUP BY category, item_purchased
)
SELECT * FROM item_rank WHERE rank_in_category = 1;

-- 6. Payment-method preference
SELECT payment_method, COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS average_purchase_amount_usd
FROM `your-project.your_dataset.customer_behavior`
GROUP BY payment_method ORDER BY customer_records DESC;
