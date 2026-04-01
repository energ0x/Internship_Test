SELECT
  q.quiz_funnel,
  p.product_name,
  p.duration,
  COUNT(DISTINCT o.order_id) AS total_purchases
FROM `marysyk-test-task.orders_table.orders` o
JOIN `marysyk-test-task.quizzes_table.quizzes` q ON o.order_email = q.quiz_submit_email
JOIN `marysyk-test-task.products_table.products` p ON o.product_id = p.product_id
WHERE o.order_status = 'approved'
GROUP BY
  q.quiz_funnel,
  p.product_name,
  p.duration
ORDER BY
  q.quiz_funnel DESC,
  total_purchases DESC;

/*
  OUTPUT SCHEMA (SUBSCRIPTION PERFORMANCE):
  -----------------------------------------------------------------------------------
  | Column Name     | Data Type | Description                                      |
  |-----------------|-----------|--------------------------------------------------|
  | quiz_funnel     | STRING    | Unique identifier for the marketing quiz funnel  |
  | product_name    | STRING    | Full name/Price identifier of the subscription   |
  | duration        | STRING    | Subscription billing cycle (e.g., 1 month)       |
  | total_purchases | INT64     | Total absolute count of successful transactions  |
  -----------------------------------------------------------------------------------
*/