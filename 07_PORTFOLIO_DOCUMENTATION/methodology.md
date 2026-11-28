# Research & Analytical Methodology

## 1. On-Chain Data Extraction (DuneSQL & DefiLlama)
- Contract-Level Filtering: Stablecoin transfer queries filter strictly by verified ERC-20 contract_address (0xaf88d065e77c8cC2239327C5EDb3A432268e5831 for Arbitrum Native USDC; 0xFd086bC7CD5C481DCC9C85ebE478A1C0b69FCbb9 for USDT) to eliminate spoofed token noise.
- Gap-Free Time Series: Continuous daily date spines ensure zero missing calendar days prior to differencing or seasonal decomposition.

## 2. Statistical & Econometric Modeling
- Stationarity & Seasonality: Augmented Dickey-Fuller (ADF) tests and ACF/PACF diagnostics verify differencing orders (d = 1) and 7-day weekly seasonality (s = 7).
- Forecasting & Regimes: Out of sample 7-day evaluations compare Log-SARIMAX, ARIMA, and Naive benchmarks using MAE, RMSE, and MAPE, alongside Markov Switching and GARCH(1,1) regime/volatility models.
- Lead-Lag & Causality: Cross-correlation matrices (Lag -3 to +3) and Granger Causality tests evaluate predictive directionality between token price, DEX volume, and TVL.