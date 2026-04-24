import pandas as pd
import numpy as np
import os

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

np.random.seed(42)
n = 1000

df = pd.DataFrame({
    "timestamp":        pd.date_range("2024-01-01", periods=n, freq="100ms"),
    "vehicle_id":       np.random.choice(["VH001", "VH002", "VH003", None], n),
    "speed_kmh":        np.random.uniform(0, 180, n).round(2),
    "radar_distance_m": np.random.uniform(0, 200, n).round(2),
    "camera_conf":      np.random.uniform(0, 1, n).round(3),
    "lidar_points":     np.random.randint(0, 5000, n),
    "lane_offset_m":    np.random.uniform(-2, 2, n).round(3),
    "sensor_fault":     np.random.choice([0, 0, 0, 1], n),  # 25% faults
})

# Inject some bad data intentionally
df.loc[10:15, "speed_kmh"] = -999        # invalid speed
df.loc[50:52, "radar_distance_m"] = None # missing radar
df.loc[200, "camera_conf"] = 5.0         # out of range

df.to_csv("data/raw/sensor_data.csv", index=False)
print(f"✅ Generated {n} rows of sensor data")