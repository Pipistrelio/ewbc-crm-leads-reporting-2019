-- Views for daily metrics (SQLite demo; portable to Postgres with minimal changes)

-- Drop if exists to keep re-runnable
DROP VIEW IF EXISTS v_leads_daily;
DROP VIEW IF EXISTS v_paid_daily;
DROP VIEW IF EXISTS v_funnel_daily;

-- 1) Daily deduped leads
CREATE VIEW v_leads_daily AS
SELECT
  created_date AS dt,
  COUNT(*)     AS leads_cnt
FROM leads
GROUP BY created_date;

-- 2) Daily payments
CREATE VIEW v_paid_daily AS
SELECT
  paid_date    AS dt,
  COUNT(*)     AS paid_cnt,
  SUM(amount)  AS revenue
FROM payments
GROUP BY paid_date;

-- 3) Funnel join (leads vs paid)
CREATE VIEW v_funnel_daily AS
SELECT
  d.dt,
  COALESCE(l.leads_cnt, 0) AS leads_cnt,
  COALESCE(p.paid_cnt, 0)  AS paid_cnt,
  CASE
    WHEN COALESCE(l.leads_cnt, 0) = 0 THEN 0.0
    ELSE ROUND(1.0 * COALESCE(p.paid_cnt, 0) / l.leads_cnt, 4)
  END AS conv_rate
FROM (
  SELECT DISTINCT created_date AS dt FROM leads
  UNION
  SELECT DISTINCT paid_date    AS dt FROM payments
) d
LEFT JOIN v_leads_daily l ON d.dt = l.dt
LEFT JOIN v_paid_daily  p ON d.dt = p.dt
ORDER BY d.dt;
