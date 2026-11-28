-- Query Name: Top Liquidity Pairs by Trading Volume & Trader Reach
-- Engine: DuneSQL (Trino)
-- Tables: dex.trades
-- Purpose: Ranks Aerodrome liquidity pairs by 30-day USD volume, trade count, and unique traders

SELECT
    token_pair,
    SUM(amount_usd) AS total_volume_usd,
    COUNT(DISTINCT tx_hash) AS trade_count,
    COUNT(DISTINCT tx_from) AS unique_traders,
    SUM(amount_usd) / NULLIF(COUNT(DISTINCT tx_hash), 0) AS avg_trade_usd
FROM dex.trades
WHERE blockchain = 'base'
  AND project = 'aerodrome'
  AND block_time >= NOW() - INTERVAL '30' DAY
  AND amount_usd > 0
GROUP BY 1
ORDER BY total_volume_usd DESC
LIMIT 500;