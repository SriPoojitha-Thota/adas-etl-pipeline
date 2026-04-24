import pandas as pd

def extract(filepath: str) -> pd.DataFrame:
    print(f"📥 Extracting data from: {filepath}")
    df = pd.read_csv(filepath, parse_dates=["timestamp"])
    print(f"   → {len(df)} rows loaded")
    return df