-- Query Name: Wallet-Level USDC Volume, Inflows, Outflows & Net Flow Segmentation
-- Engine: DuneSQL (Trino)
-- Tables: tokens.transfers
-- Contract: Native USDC on Arbitrum One (0xaf88d065e77c8cC2239327C5EDb3A432268e5831)

WITH inflows AS (
    SELECT
        "to" AS wallet,
        SUM(amount_usd) AS inflows_usd,
        COUNT(*) AS in_txs
    FROM tokens.transfers
    WHERE blockchain = 'arbitrum'
      AND contract_address = 0xaf88d065e77c8cc2239327c5edb3a432268e5831
      AND block_time >= NOW() - INTERVAL '30' DAY
      AND amount_usd > 0
    GROUP BY 1
),
outflows AS (
    SELECT
        "from" AS wallet,
        SUM(amount_usd) AS outflows_usd,
        COUNT(*) AS out_txs
    FROM tokens.transfers
    WHERE blockchain = 'arbitrum'
      AND contract_address = 0xaf88d065e77c8cc2239327c5edb3a432268e5831
      AND block_time >= NOW() - INTERVAL '30' DAY
      AND amount_usd > 0
    GROUP BY 1
)
SELECT
    COALESCE(i.wallet, o.wallet) AS wallet_address,
    COALESCE(i.inflows_usd, 0) + COALESCE(o.outflows_usd, 0) AS gross_volume_usd,
    COALESCE(i.inflows_usd, 0) AS inflows_usd,
    COALESCE(o.outflows_usd, 0) AS outflows_usd,
    COALESCE(i.inflows_usd, 0) - COALESCE(o.outflows_usd, 0) AS net_flow_usd,
    COALESCE(i.in_txs, 0) + COALESCE(o.out_txs, 0) AS transaction_count
FROM inflows i
FULL OUTER JOIN outflows o
    ON i.wallet = o.wallet
WHERE (COALESCE(i.inflows_usd, 0) + COALESCE(o.outflows_usd, 0)) > 0
ORDER BY gross_volume_usd DESC;