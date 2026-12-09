-- Credit Risk Portfolio Analytics
-- US-02: Analytical SQL Views

USE credit_risk_db;

-- View 1: Overall historical portfolio summary
CREATE OR REPLACE VIEW vw_portfolio_summary AS
SELECT
    COUNT(*) AS total_accounts,
    SUM(a.credit_limit) AS total_credit_limit,
    ROUND(AVG(a.credit_limit), 2) AS average_credit_limit,
    SUM(d.default_flag) AS defaulted_accounts,
    COUNT(*) - SUM(d.default_flag) AS non_defaulted_accounts,
    ROUND(AVG(d.default_flag) * 100, 2) AS default_rate_pct
FROM credit_accounts a
JOIN default_outcomes d
    ON a.account_id = d.account_id;


-- View 2: Monthly billing summary
CREATE OR REPLACE VIEW vw_monthly_billing_summary AS
SELECT
    billing_month,
    COUNT(*) AS total_accounts,
    SUM(bill_amount) AS total_billed_amount,
    ROUND(AVG(bill_amount), 2) AS average_bill_amount,
    MIN(bill_amount) AS minimum_bill_amount,
    MAX(bill_amount) AS maximum_bill_amount
FROM monthly_billing
GROUP BY billing_month;


-- View 3: Monthly repayment summary
CREATE OR REPLACE VIEW vw_monthly_repayment_summary AS
SELECT
    repayment_month,
    COUNT(*) AS total_accounts,
    SUM(payment_amount) AS total_payment_amount,
    ROUND(AVG(payment_amount), 2) AS average_payment_amount,
    SUM(
        CASE WHEN repayment_status > 0
        THEN 1 ELSE 0 END
    ) AS delayed_accounts,
    ROUND(
        100.0 * SUM(
            CASE WHEN repayment_status > 0
            THEN 1 ELSE 0 END
        ) / NULLIF(COUNT(repayment_status), 0),
        2
    ) AS delayed_account_rate_pct
FROM monthly_repayments
GROUP BY repayment_month;


-- View 4: Monthly financial activity summary
CREATE OR REPLACE VIEW vw_monthly_portfolio_activity AS
SELECT
    b.billing_month AS reporting_month,
    b.total_accounts,
    b.total_billed_amount,
    r.total_payment_amount,
    b.average_bill_amount,
    r.average_payment_amount,
    r.delayed_accounts,
    r.delayed_account_rate_pct
FROM vw_monthly_billing_summary b
JOIN vw_monthly_repayment_summary r
    ON b.billing_month = r.repayment_month;


-- View 5: Historical repayment status distribution
CREATE OR REPLACE VIEW vw_repayment_status_distribution AS
SELECT
    repayment_month,
    repayment_status,
    COUNT(*) AS account_count,
    SUM(payment_amount) AS total_payment_amount
FROM monthly_repayments
GROUP BY
    repayment_month,
    repayment_status;
