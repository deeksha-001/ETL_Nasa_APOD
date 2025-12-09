import json
import pandas as pd
from pathlib import Path

def transform_apod_data():
    base_dir = Path(__file__).resolve().parents[1]
    raw_dir = base_dir / "data" / "raw"
    staged_dir = base_dir / "data" / "staged"

    staged_dir.mkdir(parents=True, exist_ok=True)

    # Get the latest APOD raw JSON
    json_files = sorted(raw_dir.glob("apod_*.json"))
    if not json_files:
        raise FileNotFoundError("No APOD raw JSON files found in Data/raw/")
    
    latest_file = json_files[-1]
    print(f"Using APOD file: {latest_file}")

    # Load JSON list
    with open(latest_file, "r") as f:
        data = json.load(f)  # APOD returns a LIST when using count=n

    # Transform JSON objects → rows for DataFrame
    rows = []
    for item in data:
        rows.append({
            "date": item.get("date"),
            "title": item.get("title"),
            "explanation_full": item.get("explanation", ""),
            "explanation_short": item.get("explanation", "")[:150],
            "image_url": item.get("url"),
            "hd_image_url": item.get("hdurl"),
            "media_type": item.get("media_type", "unknown"),
            "copyright": item.get("copyright"),
            "extracted_at": pd.Timestamp.now()
        })

    df = pd.DataFrame(rows)

    # Save processed data
    output_path = staged_dir / "apod_cleaned.csv"
    df.to_csv(output_path, index=False)

    print(f"Transformed {len(df)} APOD records saved to: {output_path}")
    return df


if __name__ == "__main__":
    transform_apod_data()
