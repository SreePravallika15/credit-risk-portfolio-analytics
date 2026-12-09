-- Credit Risk Portfolio Analytics
-- US-02: Relational Database Schema
-- Database: credit_risk_db

USE credit_risk_db;

-- 1. Client information
CREATE TABLE IF NOT EXISTS clients (
    client_id INT PRIMARY KEY,
    sex SMALLINT,
    education SMALLINT,
    marriage SMALLINT,
    age SMALLINT,

    CONSTRAINT chk_client_age
        CHECK (age >= 0)
) ENGINE=InnoDB;


-- 2. Credit accounts
CREATE TABLE IF NOT EXISTS credit_accounts (
    account_id INT PRIMARY KEY,
    client_id INT NOT NULL UNIQUE,
    credit_limit DECIMAL(15, 2) NOT NULL,

    CONSTRAINT fk_account_client
        FOREIGN KEY (client_id)
        REFERENCES clients(client_id),

    CONSTRAINT chk_credit_limit
        CHECK (credit_limit >= 0)
) ENGINE=InnoDB;


-- 3. Monthly billing history
CREATE TABLE IF NOT EXISTS monthly_billing (
    account_id INT NOT NULL,
    billing_month DATE NOT NULL,
    bill_amount DECIMAL(15, 2),

    PRIMARY KEY (account_id, billing_month),

    CONSTRAINT fk_billing_account
        FOREIGN KEY (account_id)
        REFERENCES credit_accounts(account_id),

    INDEX idx_billing_month (billing_month)
) ENGINE=InnoDB;


-- 4. Monthly repayment history
CREATE TABLE IF NOT EXISTS monthly_repayments (
    account_id INT NOT NULL,
    repayment_month DATE NOT NULL,
    repayment_status SMALLINT,
    payment_amount DECIMAL(15, 2),

    PRIMARY KEY (account_id, repayment_month),

    CONSTRAINT fk_repayment_account
        FOREIGN KEY (account_id)
        REFERENCES credit_accounts(account_id),

    INDEX idx_repayment_month (repayment_month)
) ENGINE=InnoDB;


-- 5. Observed default outcomes
CREATE TABLE IF NOT EXISTS default_outcomes (
    account_id INT PRIMARY KEY,
    outcome_month DATE NOT NULL,
    default_flag TINYINT NOT NULL,

    CONSTRAINT fk_default_account
        FOREIGN KEY (account_id)
        REFERENCES credit_accounts(account_id),

    CONSTRAINT chk_default_flag
        CHECK (default_flag IN (0, 1)),

    INDEX idx_default_flag (default_flag)
) ENGINE=InnoDB;
