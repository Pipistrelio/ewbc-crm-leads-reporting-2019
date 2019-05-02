import re, sqlite3, datetime, os
BASE = os.path.dirname(os.path.dirname(__file__))
DB   = os.path.join(BASE, "ewbc_crm.db")

def norm_email(s): return s.strip().lower()
def norm_phone(s): return "".join(re.findall(r"\d+", s))

con = sqlite3.connect(DB)
cur = con.cursor()
cur.execute("DROP TABLE IF EXISTS leads")
cur.execute("""CREATE TABLE leads AS
SELECT
  MIN(lead_id) AS lead_key,
  DATE(substr(created_at,1,10)) AS created_date,
  full_name,
  LOWER(TRIM(email)) AS email_norm,
  REPLACE(REPLACE(REPLACE(phone,'-',''),' ',''),'(','') AS phone_norm,
  source,country
FROM leads_raw
GROUP BY email_norm, phone_norm;
""")
cur.execute("DROP TABLE IF EXISTS payments")
cur.execute("""CREATE TABLE payments AS
SELECT
  MIN(payment_id) AS payment_key,
  DATE(substr(paid_at,1,10)) AS paid_date,
  LOWER(TRIM(lead_email)) AS email_norm,
  REPLACE(REPLACE(lead_phone,'-',''),' ','') AS phone_norm,
  amount,currency
FROM payments_raw
WHERE amount>0
GROUP BY email_norm, phone_norm;
""")
con.commit(); con.close()
print("Normalized leads/payments written.")
