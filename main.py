from src.extractor import extract
from src.validator import validate
from src.transformer import transform
from src.loader import load
from src.report import generate_report

if __name__ == "__main__":
    print("=" * 50)
    print("  ADAS Sensor Data ETL Pipeline")
    print("=" * 50)

    # Run pipeline
    raw_df        = extract("data/raw/sensor_data.csv")
    issues        = validate(raw_df)
    clean_df      = transform(raw_df)
    load(clean_df)
    generate_report(clean_df, issues)

    print("\n✅ Pipeline completed successfully!")