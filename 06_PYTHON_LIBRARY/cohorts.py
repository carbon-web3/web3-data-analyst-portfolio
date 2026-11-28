def calculate_retention(data: pd.DataFrame, days: int = 7) -> float:
    """Calculate exact-day wallet retention rate (%) at N days post-acquisition."""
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
    """Calculate the Gini coefficient for wallet volume concentration."""
    arr = np.sort(values.dropna().values)
    n = len(arr)
    if n == 0 or arr.sum() == 0:
        return np.nan
    index = np.arange(1, n + 1)
    return ((2 * index - n - 1) * arr).sum() / (n * arr.sum())