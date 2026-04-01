WITH sub_lifespan AS (
  SELECT
    subscription_id,
    MIN(CASE WHEN order_status = 'approved' THEN DATE(event_date) END) AS start_date,
    MIN(CASE WHEN order_status = 'refunded' THEN DATE(event_date) END) AS refund_date
  FROM `marysyk-test-task.orders_table.orders`
  GROUP BY 1
),
refund_diffs AS (
  SELECT
    DATE_DIFF(refund_date, start_date, DAY) AS days_to_refund
  FROM sub_lifespan
  WHERE refund_date IS NOT NULL
    AND start_date BETWEEN '2023-06-01' AND '2023-12-31'
)

SELECT
  days_to_refund,
  COUNT(*) AS occurrences,
  ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS percent_of_total_refunds
FROM refund_diffs
GROUP BY 1
ORDER BY occurrences DESC
LIMIT 15;

/*
  OUTPUT SCHEMA (REFUND LATENCY ANALYSIS):
  -------------------------------------------------------------------------------
  | Column Name              | Data Type | Description                              |
  |--------------------------|-----------|------------------------------------------|
  | days_to_refund           | INT64     | Number of days from subscription to refund|
  | occurrences              | INT64     | Absolute count of refunds for this day    |
  | percent_of_total_refunds | FLOAT64   | Relative share of total refunds (%)      |
  -------------------------------------------------------------------------------
*/