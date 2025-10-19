
# Simple scheduler example (run manually or set as a cron job)
import time
from data_ingest.market_data import fetch_history

def run_once():
    # example: fetch AAPL 1mo
    df = fetch_history("AAPL", period="1mo", interval="1d")
    print("Fetched", len(df), "rows")

if __name__ == "__main__":
    run_once()

