-- ─────────────────────────────────────────────
-- Report 1: Transaction Type Breakdown
-- ─────────────────────────────────────────────
SELECT
    type,
    COUNT(*)                                    AS total_transactions,
    ROUND(SUM(amount)::numeric, 2)              AS total_amount,
    ROUND(AVG(amount)::numeric, 2)              AS avg_amount
FROM fact_transactions
GROUP BY type
ORDER BY total_transactions DESC;


-- ─────────────────────────────────────────────
-- Report 2: Fraud Detection
-- ─────────────────────────────────────────────
SELECT
    sender_account,
    COUNT(*)                                    AS fraud_transaction_count,
    ROUND(SUM(amount)::numeric, 2)              AS total_fraud_amount
FROM fact_transactions
WHERE is_fraud = 1
GROUP BY sender_account
ORDER BY fraud_transaction_count DESC
LIMIT 20;


-- ─────────────────────────────────────────────
-- Report 3: Balance Mismatch
-- ─────────────────────────────────────────────
SELECT
    type,
    COUNT(*)                                    AS mismatch_count,
    ROUND(AVG(amount)::numeric, 2)              AS avg_amount
FROM fact_transactions
WHERE balance_mismatch = TRUE
GROUP BY type
ORDER BY mismatch_count DESC;


-- ─────────────────────────────────────────────
-- Report 4: High Value Fraud Transactions
-- ─────────────────────────────────────────────
SELECT
    sender_account,
    type,
    ROUND(amount::numeric, 2)                   AS amount,
    sender_balance_before,
    sender_balance_after
FROM fact_transactions
WHERE is_high_value = TRUE
AND is_fraud = 1
ORDER BY amount DESC
LIMIT 20;