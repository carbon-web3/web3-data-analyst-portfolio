# Pendle Finance (Ethereum): 180-Day Econometric Forecasting, GJR-GARCH Risk & On-Chain Cohort Study

- **Live Interactive BI Dashboard:** [Pendle Finance (Ethereum): 180-Day On-Chain & Liquidity Monitor (Looker Studio)]([https://google.com](https://datastudio.google.com/reporting/d8c1b32a-9964-4178-862a-b62b0ae278bb)
- **Data Sources:** Google BigQuery (`bigquery-public-data.crypto_ethereum.token_transfers`) & DefiLlama REST APIs (`Jul 2, 2026 – Dec 28, 2026`)
- **Methodology:** `Log-SARIMAX(1,1,1)(1,0,1)[7]`, `GJR-GARCH(1,1,1)` Asymmetric Volatility & `95% VaR`, Recursive Kalman Filter Dynamic Beta (`β_t`), 2-State Markov Regime Switching, Pairwise Granger Causality, Lorenz/Gini Concentration & Cohort Retention

---

## Executive Headline Findings

| Analytical Dimension | Key Quantitative Finding |
| :--- | :--- |
| **180-Day Protocol Scale** | **4.39B USD** cumulative DEX swap volume, **3.55M USD** protocol fees, **1.05B USD** mean TVL (**461.3M USD** ending TVL), and **421.5** average daily active Ethereum `PENDLE` senders |
| **Weekly & Bi-Weekly Seasonality** | Statistically significant **Lag-7 (`ACF = +0.17`)** and **Lag-14 (`ACF = +0.21`)** volume cycles; Wednesday volume averages **~50M USD** (**2.0x** the **25M USD** daily mean) vs. **~11M USD** on Sundays |
| **Out-of-Sample TVL Forecasting** | `Log-SARIMAX(1,1,1)(1,0,1)[7]` with exogenous `PENDLE` & `ETH` prices achieves **7.41% MAPE** (**46M USD RMSE**) over a 14-day holdout window (`0.69%` error on Day 6) |
| **Asymmetric Crash Volatility** | `GJR-GARCH(1,1,1)` proves negative shocks trigger **1.6x stronger conditional variance** (`α + γ = 0.4065` vs. `α = 0.2533`), spiking annualized volatility from **~76%** to **170%–265%** while containing **93.3%** of days inside dynamic `95% VaR` |
| **Time-Varying Market Coupling** | Kalman Filter Dynamic Beta (`β_t` vs. `ETH`) ranges from **0.630** (August decoupling) to **1.230** (November leveraged drawdown), closing at **1.110** (`Static OLS β = 1.063`, `R² = 55.3%`) |
| **Markov Regime Switching** | Isolates a **Calm / Expansion** state (**57.2%** annualized vol, **7.5-day** expected duration) vs. a **High-Stress / Drawdown** state (**140.2%** annualized vol, **-0.915%/day** drift, **3.2-day** duration) |
| **Causal Flow Direction** | Granger F-tests prove unidirectional **`PENDLE Price -> TVL` causality (`p = 0.0193` at Lag 3)** (`TVL -> Price` rejected at `p = 0.5712`) and **`Active Wallets -> DEX Volume` (`p = 0.0455` at Lag 2)** |
| **Whale Concentration & Retention** | Across **24,974 unique Ethereum wallets** (**782.4M PENDLE**), **Top 1% addresses** drive **87.15%** of volume (`Gini = 0.9862`); July 2026 cohort achieved **35.7% Day-30 retention** and **122,847 PENDLE/wallet** throughput before Q4 compression |

---

## Full 11-Chart Econometric & On-Chain Visual Gallery

### 1. 180-Day Protocol Fundamentals & On-Chain Overview
![Macro Overview](charts/01_pendle_macro_overview.png)
- Pendle TVL peaked above **1.25B USD** in mid-August 2026 alongside a **~2.75 USD** `PENDLE` spot peak before retracing to **461.3M USD** (**0.926 USD** spot) by late December, while daily DEX volume exhibited episodic rollover spikes above **350M–400M USD**.

### 2. Capital Efficiency, Fee Capture Yield & Liquidity Turnover
![Capital Efficiency](charts/02_pendle_capital_efficiency.png)
- Daily protocol fees spiked to **150K–215K USD** around yield maturity windows, keeping 7-day annualized fee-to-TVL yield resilient between **0.45% and 1.80%** (**~1.70%** in late December) with turnover surges reaching **~65%** in late November.

### 3. Stationarity Diagnostics (`ADF`) & Autocorrelation (`ACF / PACF`)
![Stationarity Diagnostics](charts/03_pendle_stationarity_acf.png)
- Augmented Dickey-Fuller testing confirms raw `PENDLE` price is non-stationary (`p = 0.866`) while daily log-returns achieve strict stationarity (`p = 0.0000`), exhibiting heteroskedastic bursts (`-22%` to `+17%`) and short-memory `ACF/PACF` structure.

### 4. Weekly (`7-Day`) & Bi-Weekly (`14-Day`) Seasonality Decomposition
![Seasonality Diagnostics](charts/03b_pendle_seasonality_7d_14d.png)
- `STL` decomposition and `ACF` testing confirm statistically significant **Lag-7 (`+0.17`)** and **Lag-14 (`+0.21`)** liquidity cycles driven by mid-week `vePENDLE` epoch rollovers (**~50M USD** Wednesday average vs. **~11M USD** Sunday).

### 5. Out-of-Sample TVL Forecast (`Log-SARIMAX(1,1,1)(1,0,1)[7]`)
![SARIMAX Forecast](charts/04_pendle_sarimax_forecast.png)
- Seasonal terms (`ar.S.L7 p = 0.000`, `ma.S.L7 p = 0.000`) and white-noise residuals (`Ljung-Box p = 0.58`) yield a **7.41% out-of-sample MAPE** (**46M USD RMSE**) across a 14-day holdout window, keeping every observation inside the 95% confidence interval.

### 6. `GJR-GARCH(1,1,1)` Asymmetric Volatility & Dynamic `95% VaR`
![GJR-GARCH Volatility](charts/05_pendle_garch_volatility.png)
- Asymmetric crash sensitivity (`α = 0.2533`, `γ = 0.1532`) captures volatility spikes up to **170%–265%** during Q3/Q4 drawdowns while containing **93.3%** of trading days (`12` breaches) inside the adaptive 95% Value-at-Risk threshold.

### 7. Kalman Filter Time-Varying Market Beta (`β_t` vs. `ETH`)
![Kalman Dynamic Beta](charts/06_pendle_kalman_beta.png)
- Recursive state-space estimation reveals `PENDLE` decoupling to **0.630** in August during idiosyncratic TVL inflows before climbing to a **1.230** high-beta stress peak in November (`mean β_t = 0.947`, `Static OLS β = 1.063`).

### 8. 2-State Markov Regime Switching (`Expansion` vs. `High-Stress`)
![Markov Regime Switching](charts/07_pendle_markov_regimes.png)
- Separates **Calm / Expansion** (`57.2%` vol, `86.7%` persistence, `7.5-day` duration) from **High-Stress / Drawdown** (`140.2%` vol, `-0.915%/day` drift, `3.2-day` duration) via smoothed Bayesian regime probabilities.

### 9. Granger Causality & Lead-Lag Cross-Correlation Structure
![Granger Causality](charts/08_pendle_lead_lag_granger.png)
- Proves unidirectional **`PENDLE Price -> TVL` causality (`p = 0.0193` at Lag 3)** (`t+1 r = +0.17`, `t+3 r = +0.16`) and **`Active Wallets -> DEX Volume` (`p = 0.0455` at Lag 2)**.

### 10. On-Chain Whale Concentration & Lorenz Curve (`BigQuery 180D`)
![Whale Lorenz Curve](charts/09_pendle_whale_lorenz.png)
- Across **24,974 unique sending wallets**, **Top 1% addresses** drive **87.15%** of volume and **Top 10%** drive **98.90%** (`Gini = 0.9862`), vs. **0.04%** for the bottom 50% retail tier.

### 11. Monthly Wallet Cohort Retention & Capital Throughput (`BigQuery 180D`)
![Cohort Retention](charts/10_pendle_cohort_retention.png)
- Early Q3 expansion cohorts achieved **35.7% Day-30 retention** and **122,847 PENDLE/wallet** throughput (`Jul 2026`), compressing to **3.7% Day-30 retention** during Q4's drawdown (`Nov 2026`).
