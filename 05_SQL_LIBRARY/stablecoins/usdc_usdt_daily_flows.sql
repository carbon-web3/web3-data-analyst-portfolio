-- Query Name: Arbitrum Daily USDC & USDT Inflows, Outflows & Net Flows (30D)
-- Engine: DuneSQL (Trino)
-- Tables: tokens.transfers
-- Contracts:
--   Native USDC (Arbitrum One): 0xaf88d065e77c8cC2239327C5EDb3A432268e5831
--   USDT (Arbitrum One):        0xFd086bC7CD5C481DCC9C85ebE478A1C0b69FCbb9

WITH stablecoin_transfers AS (
    SELECT
        DATE_TRUNC('day', block_time) AS day,
        CASE
            WHEN contract_address = 0xaf88d065e77c8cc2239327c5edb3a432268e5831 THEN 'USDC'
            WHEN contract_address = 0xfd086bc7cd5c481dcc9c85ebe478a1c0b69fcbb9 THEN 'USDT'
        END AS symbol,
        "from" AS sender,
        "to" AS receiver,
        amount_usd
    FROM tokens.transfers
    WHERE blockchain = 'arbitrum'
      AND contract_address IN (
          0xaf88d065e77c8cc2239327c5edb3a432268e5831, -- Native USDC
          0xfd086bc7cd5c481dcc9c85ebe478a1c0b69fcbb9  -- USDT
      )
      AND block_time >= NOW() - INTERVAL '30' DAY
      AND amount_usd > 0
)
SELECT
    day,
    symbol,
    COUNT(*) AS transfer_count,
    COUNT(DISTINCT sender) AS active_senders,
    COUNT(DISTINCT receiver) AS active_receivers,
    SUM(amount_usd) AS gross_transfer_volume_usd,
    SUM(CASE WHEN amount_usd >= 10000 THEN amount_usd ELSE 0 END) AS institutional_inflow_usd,
    SUM(CASE WHEN amount_usd < 10000 THEN amount_usd ELSE 0 END) AS retail_outflow_usd
FROM stablecoin_transfers
GROUP BY 1, 2
ORDER BY 1 ASC, 2 ASC;