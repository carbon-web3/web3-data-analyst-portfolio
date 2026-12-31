# Web3 Data Analyst Portfolio | DeFi, Stablecoins & On-Chain Econometrics

*Author:* Carbon (Abdul-Fawas)  
*Focus Areas:* Decentralized Exchanges (DEX), Stablecoin Liquidity Flows, Wallet Segmentation & Cohort Retention, Time-Series Forecasting & Market Regime Econometrics  
*Tech Stack:* Python (Pandas, NumPy, Statsmodels, Scikit-Learn, ARCH, Prophet, Matplotlib, Seaborn), SQL (Dune Analytics), DefiLlama

---

 ## Featured Live Dashboards & Flagship Studies

- [Pendle Finance (Ethereum): 180D Econometric Forecasting, GJR-GARCH Risk & Cohort Retention](pendle-econometric-analysis/README.md) | [Live Looker Studio Dashboard](https://datastudio.google.com/reporting/d8c1b32a-9964-4178-862a-b62b0ae278bb): Full-stack BigQuery + DefiLlama API study featuring `Log-SARIMAX` (7.41% MAPE), `GJR-GARCH(1,1,1)` VaR, Kalman Dynamic Beta, Markov Regime Switching, Granger Causality, and 11 DeFiLlama-styled `300 DPI` charts.
- [Interactive DeFi Protocol TVL & Volatility Forecaster](https://carbon-defi-forecaster.streamlit.app/) — Live Python + Streamlit web app querying the DefiLlama API to compute real-time 7-day moving averages, annualized volatility, and 90% drift-volatility forecast cones across Aerodrome, Uniswap, Raydium, and Aave V3.
- [Ethereum Stablecoin Liquidity Monitor (USDC vs. USDT — 90D)](https://datastudio.google.com/reporting/7f62bd0a-2a78-4d0d-9d05-b44adf1f7b43) — Live Google Looker Studio dashboard powered by Google BigQuery SQL scanning `116.8M+` Ethereum token transfers (`$4.93T` volume across `29.6M` active wallets).
- Automated Daily DeFi ETL (`GitHub Actions`) — Scheduled CI/CD Python pipeline (`.github/workflows/daily_etl.yml` + `etl_daily_snapshot.py`) updating `data/daily_defi_tvl_snapshot.csv` daily at `00:00 UTC`.
- Enterprise BI & Tokenomics Modeling (`Power BI` + `Advanced Excel`) — Interactive Power BI Desktop dashboard with custom DAX measures (`CALCULATE`, `DIVIDE`, `ALL`) alongside a dynamic Excel tokenomics sensitivity model (`XLOOKUP`, `SUMIFS`, PivotTables, and 2-variable `What-If` data tables).

## Key Visualizations & Analytical Highlights

| 1. Aerodrome 7-Day Volume Forecast (16.97% MAPE) | 2. Multi-Week Bull & Bear Regimes (Markov Switching) |
| :---: | :---: |
| ![Aerodrome Volume Forecast](01_aero_sarimax_volume_forecast.png) | ![Markov Market Regimes](02_aero_markov_market_regimes.png) |

| 3. Price Leads TVL by 1 Day (Granger p = 0.0001) | 4. Arbitrum Whale Concentration (Gini = 0.9951) |
| :---: | :---: |
| ![Price vs TVL Correlation](03_aero_price_tvl_granger_correlation.png) | ![Arbitrum Whale Concentration](04_arbitrum_whale_concentration.png) |

| 5. Aerodrome Cohort Retention (739K Wallets) | 6. Arbitrum Stablecoin Net Flows (82.46% USDC) |
| :---: | :---: |
| ![Aerodrome Cohort Retention](05_aero_cohort_retention.png) | ![Arbitrum Stablecoin Flows](06_arbitrum_usdc_usdt_flows.png) |

## Featured Research & Notebooks

### 1. Flagship Quant Study: Aerodrome Finance (Base) — Full-Stack Econometrics
- *Notebook:* [04_FLAGSHIP_RESEARCH/008_aero_flagship_quant_research.ipynb](04_FLAGSHIP_RESEARCH/008_aero_flagship_quant_research.ipynb)
- *Scope:* 90-day multi-metric study combining DEX trading volume, TVL, wallet activity, and token price on Base.
- *Methods & Key Findings:*
  - *Volume & TVL Forecasting:* Built a seasonal *Log-SARIMAX* model cutting 7-day DEX volume forecast error to *16.97% MAPE* (22.12M USD MAE vs. 36.31M USD Naive baseline) and an *ARIMA(1,1,1)* TVL model achieving *2.18% MAPE*.
  - *Regime Switching & Volatility:* Applied *Markov Switching Regimes* (AIC = 551.45) to separate multi-week Bull Waves (+17.57%/week) from Bear/Consolidation phases (-6.53%/week), alongside *GARCH(1,1)* volatility modeling (beta = 0.9442).
  - *Cross-Metric Causality:* Proved via *Granger Causality* that token price movements lead TVL flows by 1–3 days (p = 0.0001), boosting 14-day lagged rolling correlation to +0.60–0.90.

### 2. Stablecoin Liquidity Flows: USDC vs. USDT on Arbitrum
- *Notebook:* [01_DEFI_ANALYTICS/01_usdc_usdt_stablecoin_flows.ipynb](01_DEFI_ANALYTICS/01_usdc_usdt_stablecoin_flows.ipynb)
- *Key Findings:* Quantified that *USDC drives 82.46%* of absolute stablecoin net flows on Arbitrum (vs. *17.54%* for USDT) and discovered a *2-day lead-lag correlation (+0.4246)* where DEX trading spikes precede stablecoin net inflows.

### 3. Cross-Chain Comparison: Arbitrum (EVM) vs. Solana USDC & DEX Activity
- *Notebook:* [01_DEFI_ANALYTICS/02. arbitrum_solana_usdc_dex.ipynb](01_DEFI_ANALYTICS/02.%20arbitrum_solana_usdc_dex.ipynb)
- *Key Findings:* Benchmarked daily USDC transfer scale (5x–10x higher on Solana) and demonstrated strong same-day (Lag 0) synchronization between USDC transfers and DEX volume on both *Arbitrum (+0.77)* and *Solana (+0.60)*.

### 4. Arbitrum Whale Concentration & Wallet Segmentation (1.28M Wallets)
- *Notebook:* [01_DEFI_ANALYTICS/03. arbitrum_wallet_segment_usdc_act.ipynb](01_DEFI_ANALYTICS/03.%20arbitrum_wallet_segment_usdc_act.ipynb)
- *Key Findings:* Segmented *1,288,631 Arbitrum addresses* and computed a *Gini Coefficient of 0.9951, showing the **Top 1% of wallets* generate *95.87%* of gross USDC volume and represent the only cohort with positive net inflows (+11.37M USD).

### 5. Aerodrome TVL, DEX Throughput & Z-Score Anomaly Detection
- *Notebook:* [01_DEFI_ANALYTICS/04. aero_tvl_dex.ipynb](01_DEFI_ANALYTICS/04.%20aero_tvl_dex.ipynb)
- *Key Findings:* Analyzed *9.26B USD* in 30-day DEX volume across *728,975 wallets* and *71,264 pairs, finding a *+0.87 TVL-to-volume correlation** and isolating abnormal liquidity drawdowns via rolling Z-score screening.

### 6. User Acquisition & Cohort Retention Analysis (739K Wallets)
- *Notebook:* [01_DEFI_ANALYTICS/05_aero_cohort_retention_clean.ipynb](01_DEFI_ANALYTICS/05_aero_cohort_retention_clean.ipynb)
- *Key Findings:* Tracked *739,842 unique Aerodrome traders* across monthly cohorts, measuring exact-day retention (5.38% Day 7 → 3.72% Day 30) and demonstrating that early August adopters generated *7.2x higher volume per wallet* (125.5K USD) than later cohorts.

### 7. 90-Day Price & TVL Volatility Study
- *Notebook:* [02_TIME_SERIES_ANALYTICS/06. aero_price_volatility.ipynb](02_TIME_SERIES_ANALYTICS/06.%20aero_price_volatility.ipynb)
- *Key Findings:* Established a protocol volatility hierarchy across daily DEX volume (30.89% std dev), active wallets (17.82%), token price (5.62%), and TVL (3.59%).

### 8. Aerodrome Tokenomics, Supply Dynamics & Wallet Distribution
- *Notebooks:* [03_TOKENOMICS_INCENTIVES/009_aero_tokenomics.ipynb](03_TOKENOMICS_INCENTIVES/009_aero_tokenomics.ipynb) & [03_TOKENOMICS_INCENTIVES/007_aero_wallet_segmentation.ipynb](03_TOKENOMICS_INCENTIVES/007_aero_wallet_segmentation.ipynb)
- *Scope:* Evaluation of circulating supply vs. total supply inflation, Market Cap-to-FDV overhang, and holder/trader wallet concentration on Base.
- *Key Findings:* Quantified circulating supply ratio, ongoing weekly emission dilution (veAERO incentive structure), and valuation overhang (Market Cap vs. FDV), paired with wallet-tier volume concentration across Aerodrome participants.

---

## Repository Structure
- [01_DEFI_ANALYTICS/](01_DEFI_ANALYTICS) — Stablecoin flows, cross-chain DEX, whale Gini & cohort retention
- [02_TIME_SERIES_ANALYTICS/](02_TIME_SERIES_ANALYTICS) — 90-day return distributions & rolling volatility studies
- [03_TOKENOMICS_INCENTIVES/](03_TOKENOMICS_INCENTIVES) — Token supply, emissions & FDV modeling
- [04_FLAGSHIP_RESEARCH/](04_FLAGSHIP_RESEARCH) — End-to-end SARIMAX, Markov, GARCH, Prophet & Granger study
- [05_SQL_LIBRARY/](05_SQL_LIBRARY) — Dune Analytics SQL queries for on-chain data extraction

---

## Connect
- *GitHub:* [://github.com](https://://github.com)
