import sqlite3, pandas as pd, os
BASE = os.path.dirname(os.path.dirname(__file__))
DB   = os.path.join(BASE, "ewbc_crm.db")
DATA = os.path.join(BASE, "data_sample")

os.makedirs(os.path.join(BASE, "out"), exist_ok=True)
con = sqlite3.connect(DB)
for tbl in ["leads_raw", "payments_raw"]:
    path = os.path.join(DATA, f"{tbl.split('_')[0]}.csv")
    df = pd.read_csv(path)
    df.to_sql(tbl, con, if_exists="replace", index=False)
con.close()
print("CSV imported into ewbc_crm.db")
