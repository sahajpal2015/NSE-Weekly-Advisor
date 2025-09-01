import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

st.set_page_config(page_title="NSE Weekly Advisor", layout="wide")

st.title("📊 NSE Weekly Stock Advisor")

# User input
symbols = st.text_area("Enter NSE stock symbols (comma separated):", "TCS.NS, INFY.NS, RELIANCE.NS, HDFCBANK.NS").split(",")
symbols = [s.strip() for s in symbols if s.strip()]
period = st.selectbox("Select period:", ["1mo", "3mo", "6mo", "1y"], index=0)

results = []

for symbol in symbols:
    try:
        df = yf.download(symbol, period=period, interval="1d")
        df["Return"] = df["Close"].pct_change()
        df["Cumulative"] = (1 + df["Return"]).cumprod()

        # RSI
        delta = df["Close"].diff()
        gain = (delta.where(delta > 0, 0)).rolling(14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
        rs = gain / loss
        df["RSI"] = 100 - (100 / (1 + rs))

        # MACD
        exp1 = df["Close"].ewm(span=12, adjust=False).mean()
        exp2 = df["Close"].ewm(span=26, adjust=False).mean()
        df["MACD"] = exp1 - exp2
        df["Signal"] = df["MACD"].ewm(span=9, adjust=False).mean()

        # Bollinger Bands
        df["MA20"] = df["Close"].rolling(20).mean()
        df["Upper"] = df["MA20"] + 2*df["Close"].rolling(20).std()
        df["Lower"] = df["MA20"] - 2*df["Close"].rolling(20).std()

        last = df.iloc[-1]
        results.append({
            "Symbol": symbol,
            "Price": round(last["Close"], 2),
            "RSI": round(last["RSI"], 2),
            "MACD": round(last["MACD"], 2),
            "Signal": round(last["Signal"], 2),
            "UpperBB": round(last["Upper"], 2),
            "LowerBB": round(last["Lower"], 2)
        })

    except Exception as e:
        st.error(f"Error loading {symbol}: {e}")

if results:
    df_results = pd.DataFrame(results)
    st.dataframe(df_results)

    csv = df_results.to_csv(index=False).encode("utf-8")
    st.download_button("Download Results as CSV", csv, "nse_results.csv", "text/csv")
