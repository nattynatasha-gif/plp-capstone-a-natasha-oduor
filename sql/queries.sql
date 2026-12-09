-- Revenue = SUM of item price (freight excluded), delivered orders only.

-- Q1 (JOIN + window function): Which categories drive revenue?
SELECT p.category_english,
       COUNT(DISTINCT i.order_id) AS orders,
       ROUND(SUM(i.price), 2) AS revenue,
       ROUND(100.0 * SUM(i.price) / SUM(SUM(i.price)) OVER (), 1) AS revenue_share_pct
FROM items i
JOIN products p ON p.product_id = i.product_id
JOIN orders o ON o.order_id = i.order_id
WHERE o.order_status = 'delivered'
GROUP BY p.category_english
ORDER BY revenue DESC
LIMIT 10;

-- Q2 (GROUP BY + HAVING): Which states drive revenue? States with 500+ orders only.
SELECT c.customer_state,
       COUNT(DISTINCT o.order_id) AS orders,
       ROUND(SUM(i.price), 2) AS revenue,
       ROUND(SUM(i.price) / COUNT(DISTINCT o.order_id), 2) AS revenue_per_order
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN items i ON i.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_state
HAVING COUNT(DISTINCT o.order_id) >= 500
ORDER BY revenue DESC;

-- Q3 (window function LAG): Monthly revenue and month-over-month growth.
WITH monthly AS (
    SELECT strftime('%Y-%m', o.order_purchase_timestamp) AS month,
           ROUND(SUM(i.price), 2) AS revenue
    FROM orders o
    JOIN items i ON i.order_id = o.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY month
)
SELECT month,
       revenue,
       LAG(revenue) OVER (ORDER BY month) AS prev_month_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
             / LAG(revenue) OVER (ORDER BY month), 1) AS mom_growth_pct
FROM monthly
ORDER BY month;

-- Q4: How do payment types differ? Valid payments on delivered orders only.
SELECT pay.payment_type,
       COUNT(DISTINCT pay.order_id) AS orders,
       ROUND(AVG(pay.payment_value), 2) AS avg_payment,
       ROUND(AVG(pay.payment_installments), 1) AS avg_installments
FROM payments pay
JOIN orders o ON o.order_id = pay.order_id
WHERE pay.invalid_payment = 0
  AND o.order_status = 'delivered'
GROUP BY pay.payment_type
ORDER BY orders DESC;

-- Q5: Do late deliveries get lower review scores?
SELECT CASE WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
            THEN 'late' ELSE 'on_time' END AS delivery,
       COUNT(*) AS orders,
       ROUND(AVG(r.review_score), 2) AS avg_review_score
FROM orders o
JOIN reviews r ON r.order_id = o.order_id
WHERE o.order_status = 'delivered'
  AND o.delivery_date_missing = 0
GROUP BY delivery;

-- Q6 (window function): How many orders does each customer place?
WITH per_customer AS (
    SELECT c.customer_unique_id,
           COUNT(DISTINCT o.order_id) AS order_count
    FROM orders o
    JOIN customers c ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT order_count,
       COUNT(*) AS customers,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_customers
FROM per_customer
GROUP BY order_count
ORDER BY order_count;
