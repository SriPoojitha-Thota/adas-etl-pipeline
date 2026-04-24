import pandas as pd
import sqlite3
import os

def load(df: pd.DataFrame, db_path="data/processed/sensor.db",
         csv_path="data/processed/clean_sensor.csv"):

    print("💾 Loading data...")

    # Save to CSV
    df.to_csv(csv_path, index=False)
    print(f"   → CSV saved: {csv_path}")

    # Save to SQLite
    conn = sqlite3.connect(db_path)
    df.to_sql("sensor_data", conn, if_exists="replace", index=False)
    conn.close()
    print(f"   → SQLite DB saved: {db_path}")