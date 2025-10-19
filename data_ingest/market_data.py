
import yfinance as yf
import pandas as pd
from datetime import datetime

def fetch_history(ticker: str, period="2y", interval="1d") -> pd.DataFrame:
    t = yf.Ticker(ticker)
    df = t.history(period=period, interval=interval)
    if df.empty:
        raise ValueError(f"No data for {ticker}")
    df = df.reset_index().rename(columns={"Date": "timestamp"})
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df

if __name__ == "__main__":
    # quick smoke test
    df = fetch_history("AAPL", period="1mo", interval="1d")
    print(df.tail())

