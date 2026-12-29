import os
from datetime import datetime, timezone
import pandas as pd
import requests

PROTOCOLS = ["aerodrome", "uniswap", "raydium", "aave-v3"]
BASE_URL = "https://" + "api." + "llama.fi" + "/protocol/"
OUTPUT_PATH = "data/daily_defi_tvl_snapshot.csv"

def main():
    os.makedirs("data", exist_ok=True)
    run_ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    rows = []

    for slug in PROTOCOLS:
        resp = requests.get(BASE_URL + slug, timeout=20)
        resp.raise_for_status()
        payload = resp.json()
        tvl_series = payload.get("tvl", [])
        latest_tvl = tvl_series[-1]["totalLiquidityUSD"] if tvl_series else 0.0
        rows.append({
            "snapshot_utc": run_ts,
            "protocol": slug,
            "category": payload.get("category", "DeFi"),
            "tvl_usd": round(float(latest_tvl), 2),
        })

    df_new = pd.DataFrame(rows)
    if os.path.exists(OUTPUT_PATH):
        df_old = pd.read_csv(OUTPUT_PATH)
        df_combined = pd.concat([df_old, df_new], ignore_index=True)
    else:
        df_combined = df_new

    df_combined.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved {len(rows)} protocol snapshots at {run_ts}")

if __name__ == "__main__":
    main()
