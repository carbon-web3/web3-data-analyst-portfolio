"""
Web3 & DeFi On-Chain Analytics Library (metrics.py)
Reusable functions for time-series returns, rolling volatility, Z-score anomaly detection,
exact-day wallet cohort retention, Gini inequality, and standardized time-series plotting.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def percentage_change(data: pd.Series) -> pd.Series:
    """Calculate period-over-period percentage change."""
    return data.pct_change() * 100


def rolling_average(data: pd.Series, window: int = 7) -> pd.Series:
    """Calculate a simple rolling moving average over a specified window."""
    return data.rolling(window=window).mean()


def cumulative_growth(data: pd.Series) -> pd.Series:
    """Calculate cumulative percentage growth relative to the first observation."""
    return (data / data.iloc[0] - 1) * 100


def rolling_volatility(data: pd.Series, window: int = 7) -> pd.Series:
    """Calculate rolling standard deviation of percentage returns."""
    return data.pct_change().rolling(window=window).std() * 100


def detect_anomalies(data: pd.Series, threshold: float = 2.0) -> pd.Series:
    """Identify values exceeding +/- threshold standard deviations from the mean."""
    mean_val = data.mean()
    std_val = data.std()
    z_score = (data - mean_val) / std_val
    return data[abs(z_score) > threshold]


def calculate_retention(data: pd.DataFrame, days: int = 7) -> float:
    """
    Calculate exact-day wallet retention rate (%) at N days after first observed activity.
    Assumes columns: 'wallet' and 'day' (datetime).
    """
    df = data.copy()
    df["day"] = pd.to_datetime(df["day"])
    first_seen = df.groupby("wallet")["day"].min().reset_index()
    first_seen.columns = ["wallet", "cohort_day"]

    last_date = df["day"].max()
    eligible = first_seen[first_seen["cohort_day"] + pd.Timedelta(days=days) <= last_date].copy()
    if eligible.empty:
        return np.nan

    eligible["target_day"] = eligible["cohort_day"] + pd.Timedelta(days=days)
    active_pairs = df[["wallet", "day"]].drop_duplicates()
    retained = eligible.merge(
        active_pairs,
        left_on=["wallet", "target_day"],
        right_on=["wallet", "day"],
        how="inner",
    )
    return (len(retained) / len(eligible)) * 100


def calculate_gini(values: pd.Series) -> float:
    """Calculate the Gini coefficient (0 = perfect equality, 1 = complete concentration)."""
    arr = np.sort(values.dropna().values)
    n = len(arr)
    if n == 0 or arr.sum() == 0:
        return np.nan
    index = np.arange(1, n + 1)
    return ((2 * index - n - 1) * arr).sum() / (n * arr.sum())


def plot_time_series(data: pd.Series, title: str, ylabel: str) -> None:
    """Render a clean, standardized time-series chart."""
    plt.figure(figsize=(12, 5))
    plt.plot(data.index, data.values, linewidth=2)
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()