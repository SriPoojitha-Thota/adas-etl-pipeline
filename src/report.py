import pandas as pd
import json
from datetime import datetime

def generate_report(df: pd.DataFrame, validation_issues: dict):
    print("📊 Generating summary report...")

    report = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_clean_rows": len(df),
        "validation_issues": validation_issues,
        "statistics": {
            "avg_speed_kmh":        round(df["speed_kmh"].mean(), 2),
            "max_speed_kmh":        round(df["speed_kmh"].max(), 2),
            "avg_radar_distance_m": round(df["radar_distance_m"].mean(), 2),
            "avg_camera_conf":      round(df["camera_conf"].mean(), 3),
            "risk_flag_count":      int(df["risk_flag"].sum()),
            "vehicles_seen":        df["vehicle_id"].nunique(),
        }
    }

    path = "data/processed/pipeline_report.json"
    with open(path, "w") as f:
        json.dump(report, f, indent=4)

    print(f"   → Report saved: {path}")
    print(json.dumps(report["statistics"], indent=4))
    return report