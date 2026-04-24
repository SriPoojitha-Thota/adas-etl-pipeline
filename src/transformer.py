import pandas as pd
import numpy as np

def transform(df: pd.DataFrame) -> pd.DataFrame:
    print("⚙️  Transforming data...")
    original_len = len(df)

    # Fix invalid speeds — clip to valid range
    df["speed_kmh"] = df["speed_kmh"].clip(0, 200)

    # Fix camera confidence — clip to 0–1
    df["camera_conf"] = df["camera_conf"].clip(0, 1)

    # Fill missing radar distance with column median
    df["radar_distance_m"] = df["radar_distance_m"].fillna(
        df["radar_distance_m"].median()
    )

    # Fill missing vehicle_id with "UNKNOWN"
    df["vehicle_id"] = df["vehicle_id"].fillna("UNKNOWN")

    # Add derived features
    df["speed_ms"] = (df["speed_kmh"] / 3.6).round(3)
    df["risk_flag"] = (
        (df["speed_kmh"] > 120) & (df["radar_distance_m"] < 30)
    ).astype(int)

    # Remove rows where sensor is faulty
    df = df[df["sensor_fault"] == 0].copy()
    df.drop(columns=["sensor_fault"], inplace=True)

    print(f"   → {original_len - len(df)} faulty rows removed")
    print(f"   → {len(df)} clean rows remain")
    return df