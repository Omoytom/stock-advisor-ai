
import pandas as pd
import pandas_ta as ta

def compute_technicals(df: pd.DataFrame) -> pd.DataFrame:
    # expects df with columns: 'timestamp','Open','High','Low','Close','Volume'
    df = df.copy().set_index("timestamp")
    df["rsi_14"] = ta.rsi(df["Close"], length=14)
    macd = ta.macd(df["Close"])
    df["macd"] = macd["MACD_12_26_9"]
    df["macd_signal"] = macd["MACDs_12_26_9"]
    df["ema_12"] = ta.ema(df["Close"], length=12)
    df["ema_26"] = ta.ema(df["Close"], length=26)
    df = df.dropna().reset_index()
    return df

if __name__ == "__main__":
    import yfinance as yf
    df = yf.Ticker("AAPL").history(period="3mo")
    df = df.reset_index().rename(columns={"Date":"timestamp"})
    print(compute_technicals(df).tail())

