-- Query Name: Protocol Daily DEX Volume, Trade Count & Active Traders
-- Engine: DuneSQL (Trino)
-- Tables: dex.trades
-- Purpose: Extracts daily DEX trading volume, transaction count, and unique active wallets for Aerodrome (Base)

SELECT
    DATE_TRUNC('day', block_time) AS day,
    project,
    blockchain,
    SUM(amount_usd) AS volume_usd,
    COUNT(DISTINCT tx_hash) AS tx_count,
    COUNT(DISTINCT tx_from) AS wallets_from_detail,
    AVG(amount_usd) AS avg_trade_size_usd
FROM dex.trades
WHERE blockchain = 'base'
AND project = 'aerodrome'
AND block_time >= CURRENT_DATE - INTERVAL '30' DAY
AND block_time < CURRENT_DATE
AND amount_usd > 0
GROUP BY 1, 2, 3
ORDER BY 1 ASC;