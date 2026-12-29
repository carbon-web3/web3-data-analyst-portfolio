import streamlit as st
import pandas as pd
import numpy as np
import requests

st.set_page_config(page_title="DeFi Liquidity & Volume Forecaster", layout="wide")

st.title("DeFi Protocol TVL & Volume Forecaster")
st.markdown(
    "Live on-chain liquidity tracker & 7-day statistical projection powered by **DefiLlama API** & **Python** | Built by **Abdul-Fawas (Carbon)**"
)

st.sidebar.header("Model Parameters")
protocols = {
    "Aerodrome (Base)": "aerodrome",
    "Uniswap (Multi-Chain)": "uniswap",
    "Raydium (Solana)": "raydium",
    "Aave V3 (Lending)": "aave-v3",
}
selected_label = st.sidebar.selectbox("Select DeFi Protocol:", list(protocols.keys()))
slug = protocols[selected_label]
lookback_days = st.sidebar.slider("Historical Window (Days):", min_value=30, max_value=180, value=90)
forecast_days = st.sidebar.slider("Forecast Horizon (Days):", min_value=3, max_value=14, value=7)

@st.cache_data(ttl=3600)
def fetch_protocol_tvl(protocol_slug: str) -> pd.DataFrame:
    base_url = "https://" + "api." + "llama.fi" + "/protocol/"
    resp = requests.get(base_url + protocol_slug, timeout=15)
    resp.raise_for_status()
    data = resp.json()
    tvl_list = data.get("tvl", [])
    df = pd.DataFrame(tvl_list)
    df["date"] = pd.to_datetime(df["date"], unit="s")
    df = df.rename(columns={"totalLiquidityUSD": "tvl_usd"})
    df = df[["date", "tvl_usd"]].drop_duplicates(subset=["date"]).sort_values("date")
    return df

try:
    df_raw = fetch_protocol_tvl(slug)
    df = df_raw.tail(lookback_days).copy().reset_index(drop=True)
    df["daily_return"] = df["tvl_usd"].pct_change()
    df["rolling_7d_ma"] = df["tvl_usd"].rolling(7).mean()

    latest_tvl = df["tvl_usd"].iloc[-1]
    prev_7d_tvl = df["tvl_usd"].iloc[-8] if len(df) >= 8 else df["tvl_usd"].iloc[0]
    pct_change_7d = ((latest_tvl - prev_7d_tvl) / prev_7d_tvl) * 100
    ann_vol = df["daily_return"].std() * np.sqrt(365) * 100

    col1, col2, col3 = st.columns(3)
    col1.metric("Current Protocol TVL", f"${latest_tvl / 1e9:.2f}B", f"{pct_change_7d:+.2f}% (7d)")
    col2.metric("7-Day Moving Average", f"${df['rolling_7d_ma'].iloc[-1] / 1e9:.2f}B")
    col3.metric("Annualized TVL Volatility", f"{ann_vol:.1f}%")

    mean_daily_drift = df["daily_return"].dropna().mean()
    daily_std = df["daily_return"].dropna().std()
    last_date = df["date"].iloc[-1]

    future_dates = [last_date + pd.Timedelta(days=i) for i in range(1, forecast_days + 1)]
    steps = np.arange(1, forecast_days + 1)
    projected_tvl = latest_tvl * ((1 + mean_daily_drift) ** steps)
    upper_band = projected_tvl * (1 + 1.65 * daily_std * np.sqrt(steps))
    lower_band = projected_tvl * (1 - 1.65 * daily_std * np.sqrt(steps))

    df_forecast = pd.DataFrame({
        "date": future_dates,
        "Projected TVL": projected_tvl,
        "Upper 90% Band": upper_band,
        "Lower 90% Band": lower_band,
    }).set_index("date")

    st.subheader(f"{selected_label} — Historical TVL & 7-Day Moving Average")
    chart_hist = df.set_index("date")[["tvl_usd", "rolling_7d_ma"]].rename(
        columns={"tvl_usd": "Daily TVL ($)", "rolling_7d_ma": "7D Moving Avg ($)"}
    )
    st.line_chart(chart_hist)

    st.subheader(f"{forecast_days}-Day Drift & 90% Volatility Cone Forecast")
    st.line_chart(df_forecast)

    with st.expander("View Underlying Data Table"):
        st.dataframe(df.tail(15).sort_values("date", ascending=False), use_container_width=True)

except Exception as e:
    st.error(f"Could not fetch live DefiLlama data right now: {e}")
