SELECT
  order_country,
  COUNT(DISTINCT order_email) AS orders_count
FROM `marysyk-test-task.orders_table.orders`
WHERE order_status = 'approved'
GROUP BY
  order_country
ORDER BY
  orders_count DESC;

/*
  OUTPUT SCHEMA (GEOGRAPHICAL DISTRIBUTION):
  -----------------------------------------------------------------------------------
  | Column Name   | Data Type | Description                                       |
  |---------------|-----------|---------------------------------------------------|
  | order_country | STRING    | ISO 3166-1 alpha-2 country code                   |
  | orders_count  | INT64     | Total absolute count of orders for this country   |
  -----------------------------------------------------------------------------------
*/