import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
import os
from supabase import create_client

def load_to_supabase():
    load_dotenv()

    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")

    supabase = create_client(url, key)

    base_dir = Path(__file__).resolve().parents[1]
    csv_path = base_dir / "data" / "staged" / "apod_cleaned.csv"

    df = pd.read_csv(csv_path)

    print(f"Uploading {len(df)} rows to Supabase...")

    for _, row in df.iterrows():
        supabase.table("nasa_apod").insert({
            "date": row["date"],
            "title": row["title"],
            "explanation": row["explanation_full"],
            "media_type": row["media_type"],
            "image_url": row["image_url"],
        }).execute()

    print("Successfully inserted APOD into Supabase.")

if __name__ == "__main__":
    load_to_supabase()
