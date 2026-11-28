# Web3 Data Analyst Portfolio Overview

## Summary
An end-to-end on-chain research and quantitative analytics portfolio spanning DeFi liquidity, stablecoin capital flows, cross-chain DEX activity (Arbitrum, Solana, Base), wallet segmentation, tokenomics, and time-series econometrics.

## Repository Structure
1. 01_DEFI_ANALYTICS/: Arbitrum USDC/USDT net flows (82.46% USDC share), Arbitrum vs. Solana volume comparison, 1.28M wallet Gini concentration (0.9951), Aerodrome TVL/DEX alignment (r = +0.87), and 739K wallet cohort retention.
2. 02_TIME_SERIES_ANALYTICS/: 90-day Aerodrome price dynamics, daily return volatility hierarchy (30.89% volume vs. 3.59% TVL), and ±2σ tail event analysis.
3. 03_TOKENOMICS_INCENTIVES/: Aerodrome (AERO) 500M genesis distribution, Market Cap (299.89M USD) vs. FDV (842.01M USD, 35.62% float), wallet tier segmentation, and the October 22, 2026 transition event study (-68.45% volume reset).
4. 04_FLAGSHIP_RESEARCH/: Fullstack 90-day Aerodrome econometric study featuring Log-SARIMAX (16.97% MAPE), TVL ARIMA (2.18% MAPE), Markov Switching regimes, GARCH(1,1), Prophet, Granger Causality (p = 0.0001), Isolation Forest, and Engle-Granger Cointegration.
5. 05_SQL_LIBRARY/: Reusable DuneSQL queries organized across defi, stablecoins, time_series, token_analytics, and user_analytics.
6. 06_PYTHON_LIBRARY/: Modular Python functions (metrics.py, cohorts.py, visualizations.py).