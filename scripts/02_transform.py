import pandas as pd

RAW_DATA_PATH   = "data/raw/PS_20174392719_1491204439457_log.csv"
CLEAN_DATA_PATH = "data/cleaned_transactions.csv"

# ── LOAD ─────────────────────────────────────────────
df = pd.read_csv(RAW_DATA_PATH, nrows=100000)
print(f"Rows loaded: {len(df):,}")

#  STEP 1: RENAME COLUMNS 
# Make column names clean and readable
df = df.rename(columns={
    "nameOrig"       : "sender_account",
    "nameDest"       : "receiver_account",
    "oldbalanceOrg"  : "sender_balance_before",
    "newbalanceOrig" : "sender_balance_after",
    "oldbalanceDest" : "receiver_balance_before",
    "newbalanceDest" : "receiver_balance_after",
    "isFraud"        : "is_fraud",
    "isFlaggedFraud" : "is_flagged_fraud"
})
print("Step 1 done: Columns renamed")

#  STEP 2: STANDARDISE TEXT
# Make all transaction types uppercase and remove spaces
df["type"] = df["type"].str.upper().str.strip()
print("Step 2 done: Text standardised")

# STEP 3: ADD USEFUL COLUMNS

# Convert step to hours (1 step = 1 hour)
df["hour_of_day"] = df["step"] % 24

# Flag transactions where sender balance dropped to zero
df["balance_drained"] = (df["sender_balance_after"] == 0) & \
                        (df["sender_balance_before"] > 0)

# Flag transactions where amount is unusually high
# Anything above 3x the average amount
mean_amount = df["amount"].mean()
df["is_high_value"] = df["amount"] > (mean_amount * 3)

# Check if sender balance change matches the amount
# In a genuine transaction: old_balance - amount = new_balance
# If it doesn't match → suspicious
df["balance_mismatch"] = abs(
    (df["sender_balance_before"] - df["amount"]) - df["sender_balance_after"]
) > 1  # allowing tiny rounding difference of 1

print("Step 3 done: New columns added")
print(f"   High value transactions  : {df['is_high_value'].sum():,}")
print(f"   Balance drained accounts : {df['balance_drained'].sum():,}")
print(f"   Balance mismatches       : {df['balance_mismatch'].sum():,}")

# ── STEP 4: REMOVE DUPLICATES ────────────────────────
before = len(df)
df = df.drop_duplicates()
print(f" Step 4 done: Removed {before - len(df)} duplicates")

# ── STEP 5: SAVE CLEANED FILE ────────────────────────
df.to_csv(CLEAN_DATA_PATH, index=False)
print(f"\n Cleaned data saved to: {CLEAN_DATA_PATH}")
print(f"   Final row count: {len(df):,}")
print(f"   Final columns  : {list(df.columns)}")