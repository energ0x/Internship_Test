WITH quiz_users AS (
  SELECT DISTINCT
    q.quiz_submit_email,
    q.quiz_funnel,
    u.user_age,
    u.user_gender
  FROM `marysyk-test-task.quizzes_table.quizzes` q
  JOIN `marysyk-test-task.users_table.users` u ON q.quiz_submit_email = u.user_email
),

buyers AS (
  SELECT DISTINCT
    order_email
  FROM `marysyk-test-task.orders_table.orders`
  WHERE order_status = 'approved'
)

SELECT
  qu.quiz_funnel,
  qu.user_gender,
  qu.user_age,
  COUNT(DISTINCT qu.quiz_submit_email) AS total_quiz_users,
  COUNT(DISTINCT b.order_email) AS total_buyers,
  ROUND(SAFE_DIVIDE(COUNT(DISTINCT b.order_email), COUNT(DISTINCT qu.quiz_submit_email)) * 100, 2) AS conversion_rate_percent
FROM quiz_users qu
LEFT JOIN buyers b ON qu.quiz_submit_email = b.order_email
GROUP BY
  qu.quiz_funnel,
  qu.user_gender,
  qu.user_age
ORDER BY
  conversion_rate_percent DESC;

/*
  OUTPUT SCHEMA (CONVERSION ANALYSIS):
  ---------------------------------------------------------------------------------------
  | Column Name             | Data Type | Description                                   |
  |-------------------------|-----------|-----------------------------------------------|
  | quiz_funnel             | STRING    | Name/Identifier of the marketing funnel       |
  | user_gender             | STRING    | User gender collected from the quiz           |
  | user_age                | INT64     | User age collected from the quiz              |
  | total_quiz_users        | INT64     | Total number of users who completed the quiz  |
  | total_buyers            | INT64     | Number of users who completed a purchase      |
  | conversion_rate_percent | FLOAT64   | Conversion rate from quiz to purchase (%)     |
  ---------------------------------------------------------------------------------------
*/