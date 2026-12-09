-- US-02: Database Integrity Validation

USE credit_risk_db;

-- 1. Record count reconciliation
SELECT 'clients' AS table_name, COUNT(*) AS record_count
FROM clients
UNION ALL
SELECT 'credit_accounts', COUNT(*)
FROM credit_accounts
UNION ALL
SELECT 'monthly_billing', COUNT(*)
FROM monthly_billing
UNION ALL
SELECT 'monthly_repayments', COUNT(*)
FROM monthly_repayments
UNION ALL
SELECT 'default_outcomes', COUNT(*)
FROM default_outcomes;

-- 2. Referential integrity
SELECT 'Orphan accounts' AS validation_check,
       COUNT(*) AS violations
FROM credit_accounts a
LEFT JOIN clients c ON a.client_id = c.client_id
WHERE c.client_id IS NULL

UNION ALL

SELECT 'Orphan billing records', COUNT(*)
FROM monthly_billing b
LEFT JOIN credit_accounts a ON b.account_id = a.account_id
WHERE a.account_id IS NULL

UNION ALL

SELECT 'Orphan repayment records', COUNT(*)
FROM monthly_repayments r
LEFT JOIN credit_accounts a ON r.account_id = a.account_id
WHERE a.account_id IS NULL

UNION ALL

SELECT 'Orphan default outcomes', COUNT(*)
FROM default_outcomes d
LEFT JOIN credit_accounts a ON d.account_id = a.account_id
WHERE a.account_id IS NULL;

-- 3. Incomplete billing history
SELECT COUNT(*) AS incomplete_billing_accounts
FROM (
    SELECT a.account_id
    FROM credit_accounts a
    LEFT JOIN monthly_billing b
        ON a.account_id = b.account_id
    GROUP BY a.account_id
    HAVING COUNT(b.billing_month) <> 6
) AS billing_validation;

-- 4. Incomplete repayment history
SELECT COUNT(*) AS incomplete_repayment_accounts
FROM (
    SELECT a.account_id
    FROM credit_accounts a
    LEFT JOIN monthly_repayments r
        ON a.account_id = r.account_id
    GROUP BY a.account_id
    HAVING COUNT(r.repayment_month) <> 6
) AS repayment_validation;

-- 5. Missing default outcomes
SELECT COUNT(*) AS missing_default_outcomes
FROM credit_accounts a
LEFT JOIN default_outcomes d
    ON a.account_id = d.account_id
WHERE d.account_id IS NULL;

-- 6. Invalid default outcomes
SELECT COUNT(*) AS invalid_default_outcomes
FROM default_outcomes
WHERE default_flag NOT IN (0, 1);

-- 7. Portfolio summary
SELECT * FROM vw_portfolio_summary;
