import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as gost.set_page_config(page_title="AI Stock Dashboard", layout="wide")
st.success("Dashboard is running!")
st.title("📈 AI Stock Signal Dashboard")
st.caption("Educational stock analysis only")

ticker = st.selectbox("Choose a company", ["AAPL", "MSFT", "TSLA"])
period = st.selectbox("Historical period", ["6mo", "1y", "2y"])

if st.button("Analyse Stock"):
   if st.button("Analyse Stock"):
    if data.empty:
        st.error("Stock data unavailable.")
    else:
        close = data["Close"].squeeze()
        sma20 = close.rolling(20).mean()
        sma50 = close.rolling(50).mean()

        delta = close.diff()
        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)
        avg_gain = gain.rolling(14).mean()
        avg_loss = loss.rolling(14).mean()
        rsi = 100 - (100 / (1 + avg_gain / avg_loss))

        price = float(close.iloc[-1])
        latest_rsi = float(rsi.iloc[-1])

        if sma20.iloc[-1] > sma50.iloc[-1] and latest_rsi > 50:
            signal = "BUY"
        elif sma20.iloc[-1] < sma50.iloc[-1] and latest_rsi < 50:
            signal = "SELL"
        else:
            signal = "HOLD"

        st.metric("Latest closing price", round(price, 2))
        st.metric("RSI", round(latest_rsi, 2))
        st.subheader("Experimental signal")
        st.write(signal)

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=close.index, y=close, name="Stock Price"))
        fig.add_trace(go.Scatter(x=close.index, y=sma20, name="SMA 20"))
        fig.add_trace(go.Scatter(x=close.index, y=sma50, name="SMA 50"))
        fig.update_layout(title=f"{ticker} Stock Analysis")
        st.plotly_chart(fig, use_container_width=True)

        df = pd.DataFrame({
            "Date": close.index,
            "Price": close.values,
            "SMA20": sma20.values,
            "SMA50": sma50.values,
            "RSI": rsi.values
        })

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "📥 Download CSV",
            csv,
            "stock_report.csv",
            "text/csv"
        )

st.info("Educational signals only. Not reliable predictions or investment recommendations.")
