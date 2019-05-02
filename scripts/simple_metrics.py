import sqlite3, csv, os
BASE = os.path.dirname(os.path.dirname(__file__))
DB   = os.path.join(BASE, "ewbc_crm.db")
OUT  = os.path.join(BASE, "out", "reports")
os.makedirs(OUT, exist_ok=True)

con = sqlite3.connect(DB)
cur = con.cursor()
cur.execute("DROP TABLE IF EXISTS fct_daily")
cur.execute("""CREATE TABLE fct_daily AS
SELECT
  d.dt,
  COALESCE(l.leads_cnt,0) AS leads,
  COALESCE(p.paid_cnt,0) AS paid,
  ROUND(COALESCE(p.paid_cnt,0)*1.0/NULLIF(l.leads_cnt,0),4) AS conv
FROM
 (SELECT DISTINCT DATE(created_date) AS dt FROM leads
  UNION
  SELECT DISTINCT DATE(paid_date) FROM payments) d
LEFT JOIN
 (SELECT created_date AS dt, COUNT(*) AS leads_cnt FROM leads GROUP BY 1) l ON d.dt=l.dt
LEFT JOIN
 (SELECT paid_date AS dt, COUNT(*) AS paid_cnt FROM payments GROUP BY 1) p ON d.dt=p.dt
ORDER BY dt;
""")
rows = cur.execute("SELECT * FROM fct_daily").fetchall()
with open(os.path.join(OUT,"daily_metrics.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["dt","leads","paid","conv"]); w.writerows(rows)
con.close()
print("Exported out/reports/daily_metrics.csv")
