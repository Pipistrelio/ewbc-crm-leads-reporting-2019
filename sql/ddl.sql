CREATE TABLE IF NOT EXISTS leads_raw(
  lead_id INTEGER PRIMARY KEY,
  created_at TEXT,
  full_name TEXT,
  email TEXT,
  phone TEXT,
  source TEXT,
  country TEXT
);

CREATE TABLE IF NOT EXISTS payments_raw(
  payment_id INTEGER PRIMARY KEY,
  paid_at TEXT,
  lead_email TEXT,
  lead_phone TEXT,
  amount REAL,
  currency TEXT
);
