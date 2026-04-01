SELECT
  q.quiz_funnel,
  u.order_country,
  COUNT(DISTINCT q.quiz_submit_email) AS users_count,
  ROUND(COUNT(DISTINCT q.quiz_submit_email) * 100.0 / SUM(COUNT(DISTINCT q.quiz_submit_email)) OVER(PARTITION BY q.quiz_funnel), 2) AS country_share_percent
FROM `marysyk-test-task.quizzes_table.quizzes` q
JOIN `marysyk-test-task.orders_table.orders` u ON q.quiz_submit_email = u.order_email
GROUP BY 1, 2
ORDER BY 1, users_count DESC;

/*
  OUTPUT SCHEMA:
  ---------------------------------------------------------------------------
  | Column Name           | Data Type | Description                         |
  |-----------------------|-----------|-------------------------------------|
  | quiz_funnel           | STRING    | Identifier of the marketing funnel  |
  | order_country         | STRING    | Country code (e.g., 'US', 'CA')     |
  | users_count           | INT64     | Total absolute count of users       |
  | country_share_percent | FLOAT64   | Relative share of the country (%)   |
  ---------------------------------------------------------------------------
*/