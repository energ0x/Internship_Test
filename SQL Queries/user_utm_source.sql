SELECT
  q.quiz_funnel,
  CASE
    WHEN u.user_utm_source = 'facebok.com' THEN 'facebook.com'
    WHEN u.user_utm_source IS NULL OR u.user_utm_source = '' THEN 'organic/unknown'
    ELSE u.user_utm_source
  END AS cleaned_utm_source,
  COUNT(DISTINCT q.quiz_submit_email) AS users_count
FROM `marysyk-test-task.quizzes_table.quizzes` q
JOIN `marysyk-test-task.users_table.users` u ON q.quiz_submit_email = u.user_email
GROUP BY
  q.quiz_funnel,
  cleaned_utm_source
ORDER BY
  q.quiz_funnel DESC,
  users_count DESC;

/*
  OUTPUT SCHEMA (TRAFFIC SOURCE ANALYSIS):
  -----------------------------------------------------------------------------------
  | Column Name        | Data Type | Description                                    |
  |--------------------|-----------|------------------------------------------------|
  | quiz_funnel        | STRING    | Unique identifier for the marketing quiz funnel|
  | cleaned_utm_source | STRING    | Formatted/cleaned source of the traffic (UTM)  |
  | users_count        | INT64     | Total absolute count of users from this source |
  -----------------------------------------------------------------------------------
*/