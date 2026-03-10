import pandas as pd

RAW_DATA_PATH = "data/raw/PS_20174392719_1491204439457_log.csv"

def extract_data(filepath):
    print(f"Loading data from: {filepath}")
    
    # Only loads first 100,000 rows since file is very large
    df = pd.read_csv(filepath, nrows=100000)
    
    print("\n── BASIC INFO ──────────────────────────")
    print(f"Total rows     : {len(df):,}")
    print(f"Total columns  : {len(df.columns)}")
    print(f"\nColumn names   : {list(df.columns)}")
    
    print("\n── FIRST 5 ROWS ────────────────────────")
    print(df.head())
    
    print("\n── NULL VALUES ─────────────────────────")
    print(df.isnull().sum())
    
    print("\n── DATA TYPES ──────────────────────────")
    print(df.dtypes)
    
    return df


extract_data(RAW_DATA_PATH)
