"""
Web3 & DeFi Visualization Library (visualizations.py)
10 standardized Matplotlib and Seaborn chart templates for on-chain analytics.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def time_series_chart(data: pd.Series, title: str, ylabel: str) -> None:
    """1. Standard single-metric time-series line chart."""
    plt.figure(figsize=(12, 5))
    plt.plot(data.index, data.values, linewidth=2)
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def dual_metric_marker_chart(
    df: pd.DataFrame,
    col1: str,
    col2: str,
    label1: str,
    label2: str,
    title: str,
    ylabel: str,
) -> None:
    """2. Compare two metrics on the same axis using circular data markers (marker='o')."""
    plt.figure(figsize=(12, 5))
    plt.plot(df.index, df[col1], marker="o", linewidth=2, label=label1)
    plt.plot(df.index, df[col2], marker="o", linewidth=2, label=label2)
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel(ylabel)
    plt.legend()
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def tvl_volume_chart(df: pd.DataFrame) -> None:
    """3. Dual-axis line chart comparing TVL (USD) against Trading Volume (USD)."""
    fig, ax1 = plt.subplots(figsize=(12, 5))

    line1 = ax1.plot(df.index, df["tvl_usd"], color="tab:blue", linewidth=2, label="TVL (USD)")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("TVL (USD)", color="tab:blue")

    ax2 = ax1.twinx()
    line2 = ax2.plot(df.index, df["volume_usd"], color="tab:orange", linewidth=2, label="Volume (USD)")
    ax2.set_ylabel("Volume (USD)", color="tab:orange")

    lines = line1 + line2
    labels = [line.get_label() for line in lines]
    ax1.legend(lines, labels, loc="upper left")

    plt.title("TVL versus Trading Volume")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def flow_chart(df: pd.DataFrame) -> None:
    """4. Grouped bar chart comparing daily capital inflows versus outflows."""
    ax = df[["inflow_usd", "outflow_usd"]].plot(kind="bar", figsize=(12, 5))
    ax.set_title("Daily Inflows versus Outflows")
    ax.set_xlabel("Date")
    ax.set_ylabel("Value (USD)")
    plt.xticks(rotation=45)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()


def user_growth_chart(df: pd.DataFrame) -> None:
    """5. Daily active wallet participation trend chart."""
    plt.figure(figsize=(12, 5))
    plt.plot(df.index, df["active_wallets"], marker="o", linewidth=2, color="tab:green")
    plt.title("Daily Active Wallet Growth")
    plt.xlabel("Date")
    plt.ylabel("Active Wallets")
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def token_supply_chart(df: pd.DataFrame) -> None:
    """6. Historical circulating token supply trajectory chart."""
    plt.figure(figsize=(12, 5))
    plt.plot(df["day"], df["circulating_supply"], linewidth=2, color="tab:purple")
    plt.title("Historical Circulating Token Supply")
    plt.xlabel("Date")
    plt.ylabel("Tokens")
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def retention_heatmap(retention_table: pd.DataFrame) -> None:
    """7. Cohort retention matrix heatmap."""
    plt.figure(figsize=(12, 6))
    sns.heatmap(retention_table, annot=True, fmt=".1f", cmap="Blues")
    plt.title("User Cohort Retention (%)")
    plt.xlabel("Days Since First Observed Activity")
    plt.ylabel("Cohort")
    plt.tight_layout()
    plt.show()


def correlation_heatmap(df: pd.DataFrame) -> None:
    """8. Numeric feature correlation matrix heatmap."""
    corr = df.corr(numeric_only=True)
    plt.figure(figsize=(9, 6))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.title("Metric Correlation Matrix")
    plt.tight_layout()
    plt.show()


def anomaly_detection_chart(data: pd.Series, threshold: float = 2.0, title: str = "Z-Score Anomaly Detection") -> None:
    """9. Time-series plot highlighting statistical outliers beyond +/- threshold std dev."""
    z_scores = (data - data.mean()) / data.std()
    anomalies = data[abs(z_scores) > threshold]

    plt.figure(figsize=(12, 5))
    plt.plot(data.index, data.values, linewidth=1.8, label="Observed Series")
    plt.scatter(anomalies.index, anomalies.values, color="red", s=60, zorder=5, label=f"Anomalies (|z| > {threshold})")
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Value")
    plt.legend()
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def lorenz_concentration_chart(values: pd.Series, title: str = "Wallet Volume Concentration (Lorenz Curve)") -> None:
    """10. Lorenz inequality curve visualizing whale vs. retail volume concentration."""
    arr = np.sort(values.dropna().values)
    cum_pop = np.arange(1, len(arr) + 1) / len(arr)
    cum_vol = np.cumsum(arr) / arr.sum()

    plt.figure(figsize=(8, 6))
    plt.plot(cum_pop, cum_vol, linewidth=2, label="Observed Lorenz Curve")
    plt.plot([0, 1], [0, 1], linestyle="--", color="red", label="Line of Perfect Equality")
    plt.fill_between(cum_pop, cum_vol, cum_pop, alpha=0.15)
    plt.title(title)
    plt.xlabel("Cumulative Share of Wallets")
    plt.ylabel("Cumulative Share of Volume")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()