-- ShopScope SQL analysis (SQLite compatible)
-- Run against data/processed/customer_behavior.db, table: customer_behavior.

-- Q1. Category contribution and average purchase amount
SELECT category,
       COUNT(*) AS customer_records,
       ROUND(SUM(purchase_amount_usd), 2) AS observed_purchase_amount_usd,
       ROUND(AVG(purchase_amount_usd), 2) AS avg_purchase_amount_usd
FROM customer_behavior
GROUP BY category
ORDER BY observed_purchase_amount_usd DESC;

-- Q2. Age-group comparison
SELECT age_group,
       COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS avg_purchase_amount_usd,
       ROUND(AVG(review_rating), 2) AS avg_review_rating
FROM customer_behavior
GROUP BY age_group
ORDER BY age_group;

-- Q3. Subscriber vs non-subscriber comparison
SELECT subscription_status,
       COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS avg_purchase_amount_usd,
       ROUND(AVG(previous_purchases), 2) AS avg_previous_purchases
FROM customer_behavior
GROUP BY subscription_status;

-- Q4. Discount vs no-discount comparison (association only, not causal lift)
SELECT discount_applied,
       COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS avg_purchase_amount_usd,
       ROUND(AVG(review_rating), 2) AS avg_review_rating
FROM customer_behavior
GROUP BY discount_applied;

-- Q5. Season-level purchase patterns
SELECT season,
       COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS avg_purchase_amount_usd,
       ROUND(SUM(purchase_amount_usd), 2) AS observed_purchase_amount_usd
FROM customer_behavior
GROUP BY season
ORDER BY avg_purchase_amount_usd DESC;

-- Q6. Top product within each category (window function)
WITH item_rank AS (
    SELECT category, item_purchased,
           COUNT(*) AS customer_records,
           ROUND(AVG(purchase_amount_usd), 2) AS avg_purchase_amount_usd,
           ROW_NUMBER() OVER (
               PARTITION BY category ORDER BY COUNT(*) DESC, AVG(purchase_amount_usd) DESC
           ) AS rn
    FROM customer_behavior
    GROUP BY category, item_purchased
)
SELECT category, item_purchased, customer_records, avg_purchase_amount_usd
FROM item_rank
WHERE rn = 1
ORDER BY category;

-- Q7. Payment-method preferences
SELECT payment_method, COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS avg_purchase_amount_usd
FROM customer_behavior
GROUP BY payment_method
ORDER BY customer_records DESC;

-- Q8. Prior-purchase count proxy segments
SELECT loyalty_proxy, COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS avg_purchase_amount_usd,
       ROUND(AVG(review_rating), 2) AS avg_review_rating
FROM customer_behavior
GROUP BY loyalty_proxy
ORDER BY customer_records DESC;

-- Q9. Discount and promo-code overlap
SELECT discount_applied, promo_code_used,
       COUNT(*) AS customer_records,
       ROUND(AVG(purchase_amount_usd), 2) AS avg_purchase_amount_usd
FROM customer_behavior
GROUP BY discount_applied, promo_code_used
ORDER BY customer_records DESC;

-- Q10. Shipping preference by category
SELECT category, shipping_type, COUNT(*) AS customer_records
FROM customer_behavior
GROUP BY category, shipping_type
ORDER BY category, customer_records DESC;
