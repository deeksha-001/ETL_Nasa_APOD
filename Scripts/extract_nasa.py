import json
from pathlib import Path
from datetime import datetime
import requests

# ------- Directory Setup -------
DATA_DIR = Path(__file__).resolve().parents[1] / "Data" / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)

API_KEY = "kgI7hU8Hj9rZDNKKzASbTOZhz7xY9DlYIQj0CkOY"   # put your NASA API key here


def download_image(image_url, prefix="apod"):
    """Download the APOD image into raw folder."""
    try:
        img_data = requests.get(image_url).content
        filename = DATA_DIR / f"{prefix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        filename.write_bytes(img_data)
        print(f"Image downloaded → {filename}")
    except Exception as e:
        print(f"Could not download image: {e}")


def extract_apod(count=1):
    """Extract NASA APOD metadata + download images."""

    url = "https://api.nasa.gov/planetary/apod?api_key=kgI7hU8Hj9rZDNKKzASbTOZhz7xY9DlYIQj0CkOY"
    params = {
        "api_key": API_KEY,
        "count": count
    }

    print("Fetching NASA APOD data...")
    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()   # list of items (because count=n)

    # Save raw JSON file
    json_path = DATA_DIR / f"apod_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    json_path.write_text(json.dumps(data, indent=2))
    print(f"Raw APOD JSON saved → {json_path}")

    # Download images
    for item in data:
        if item.get("media_type") == "image":
            prefix = item.get("date", "apod")
            download_image(item["url"], prefix)

    return data


if __name__ == "__main__":
    extract_apod(count=1)



