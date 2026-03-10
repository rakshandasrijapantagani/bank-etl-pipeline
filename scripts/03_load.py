import pandas as pd
from sqlalchemy import create_engine

CLEAN_DATA_PATH = "data/cleaned_transactions.csv"

# ── DATABASE CONNECTION ───────────────────────────────
# Replace 'your_password' with your PgAdmin password
engine = create_engine("postgresql://postgres:B%40ekseungjo7@localhost:5432/bank_etl")

print("Connecting to database...")

# ── LOAD DATA ─────────────────────────────────────────
df = pd.read_csv(CLEAN_DATA_PATH)
print(f"Rows to load: {len(df):,}")

df.to_sql(
    name      = "fact_transactions",  # table name we created
    con       = engine,
    if_exists = "append",             # add to existing table
    index     = False,                # don't add row numbers
    chunksize = 1000                  # load 1000 rows at a time
)

print(f" Successfully loaded {len(df):,} rows into PostgreSQL!")
print("Go to PgAdmin and check your fact_transactions table")