"""Download the tutorial author's public customer-shopping CSV.

Run: python download_dataset.py
The original file is saved to data/raw/customer_shopping_behavior.csv.
"""
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://raw.githubusercontent.com/amlanmohanty1/customer-trends-data-analysis-SQL-Python-PowerBI/main/customer_shopping_behavior.csv"
DEST = Path(__file__).parent / "data" / "raw" / "customer_shopping_behavior.csv"


def main():
    DEST.parent.mkdir(parents=True, exist_ok=True)
    request = Request(URL, headers={"User-Agent": "ShopScope-Portfolio-Project/1.0"})
    try:
        with urlopen(request, timeout=30) as response:
            content = response.read()
        if not content.startswith(b"Customer ID,") and not content.startswith(b"\xef\xbb\xbfCustomer ID,"):
            raise ValueError("The downloaded file did not look like the expected CSV.")
        DEST.write_bytes(content)
        print(f"Downloaded {len(content):,} bytes to {DEST}")
        print("Source: Amlan Mohanty's public project repository (see DATASET_CARD.md).")
    except Exception as exc:
        raise SystemExit(f"Download failed: {exc}\nKeep the demo dataset for practice, or retry when internet is available.")

if __name__ == "__main__":
    main()
