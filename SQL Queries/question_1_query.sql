WITH quiz_cohorts AS (
  SELECT
    quiz_funnel,
    FORMAT_TIMESTAMP('%Y-%m', datetime) AS cohort_month, --remove day from datetime
    quiz_submit_email
  FROM `marysyk-test-task.quizzes_table.quizzes`
  GROUP BY quiz_funnel, cohort_month, quiz_submit_email --in case user completed quiz multiple times
),

successful_orders AS (
  SELECT DISTINCT
    order_email --made distinct to not count subscription renewals
  FROM `marysyk-test-task.orders_table.orders`
  WHERE order_status = 'approved'
)

SELECT
  quiz_cohorts.quiz_funnel,
  quiz_cohorts.cohort_month,
  COUNT(DISTINCT quiz_cohorts.quiz_submit_email) AS total_quiz_users,
  COUNT(DISTINCT successful_orders.order_email) AS total_purchased_users,
  ROUND(SAFE_DIVIDE(COUNT(DISTINCT successful_orders.order_email), COUNT(DISTINCT quiz_cohorts.quiz_submit_email)) * 100, 2) AS conversion_rate_percent
FROM quiz_cohorts
LEFT JOIN successful_orders ON quiz_cohorts.quiz_submit_email = successful_orders.order_email
GROUP BY
  quiz_cohorts.quiz_funnel,
  quiz_cohorts.cohort_month
ORDER BY
  conversion_rate_percent DESC,
  quiz_cohorts.cohort_month DESC;

/*
  OUTPUT SCHEMA (MONTHLY COHORT CONVERSION):
  ---------------------------------------------------------------------------------------
  | Column Name             | Data Type | Description                                   |
  |-------------------------|-----------|-----------------------------------------------|
  | quiz_funnel             | STRING    | Unique identifier for the marketing funnel    |
  | cohort_month            | STRING    | Month of the quiz completion (YYYY-MM)        |
  | total_quiz_users        | INT64     | Total users who completed the quiz that month |
  | total_purchased_users   | INT64     | Users from the cohort who made a purchase     |
  | conversion_rate_percent | FLOAT64   | Conversion rate from quiz to purchase (%)     |
  ---------------------------------------------------------------------------------------
*/