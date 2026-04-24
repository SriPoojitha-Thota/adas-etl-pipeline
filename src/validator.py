import pandas as pd

def validate(df: pd.DataFrame) -> dict:
    print("🔍 Running validation checks...")
    issues = {}

    # 1. Null checks
    nulls = df.isnull().sum()
    issues["null_counts"] = nulls[nulls > 0].to_dict()

    # 2. Speed must be 0–200
    bad_speed = df[(df["speed_kmh"] < 0) | (df["speed_kmh"] > 200)]
    issues["invalid_speed_rows"] = len(bad_speed)

    # 3. Camera confidence must be 0–1
    bad_conf = df[(df["camera_conf"] < 0) | (df["camera_conf"] > 1)]
    issues["invalid_camera_conf_rows"] = len(bad_conf)

    # 4. Sensor fault rate
    fault_rate = df["sensor_fault"].mean() * 100
    issues["sensor_fault_rate_pct"] = round(fault_rate, 2)

    # 5. Duplicate timestamps
    dupes = df.duplicated(subset=["timestamp"]).sum()
    issues["duplicate_timestamps"] = int(dupes)

    for k, v in issues.items():
        print(f"   → {k}: {v}")

    return issues