-- 1. Churn rate by Contract type
SELECT Contract,COUNT(*) as total_customers,
SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as churned_customers,
ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as churn_rate_pct
FROM customers
GROUP BY Contract
ORDER BY churn_rate_pct DESC;

-- 2. Churn rate by Payment Method
SELECT PaymentMethod,COUNT(*) as total_customers,
SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as churned_customers,
ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as churn_rate_pct
FROM customers
GROUP BY PaymentMethod
ORDER BY churn_rate_pct DESC;

-- 3. Churn rate by Tenure Group (cohort analysis)
SELECT CASE WHEN tenure <= 12 THEN 'New Customer (0-12 mo)'
WHEN tenure <= 24 THEN 'Established Customer (13-24 mo)'
ELSE 'Loyal Customer (25+ mo)' END as tenure_group,
COUNT(*) as total_customers,
SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as churned_customers,
ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as churn_rate_pct
FROM customers
GROUP BY tenure_group
ORDER BY churn_rate_pct DESC;

-- 4. CTE: Tenure group × Contract type breakdown
WITH tenure_buckets AS (
    SELECT customerID,Contract,Churn,
    CASE WHEN tenure <= 12 THEN 'New Customer (0-12 mo)'
    WHEN tenure <= 24 THEN 'Established Customer (13-24 mo)'
    ELSE 'Loyal Customer (25+ mo)'END as tenure_group
    FROM customers
)
SELECT tenure_group,Contract,COUNT(*) as total_customers
FROM tenure_buckets
GROUP BY tenure_group, Contract
ORDER BY tenure_group, Contract;

-- 5. Window function: Top 5 highest-paying churned customers per contract type
WITH ranked_churners AS (
    SELECT customerID,Contract,MonthlyCharges,
    RANK() OVER (PARTITION BY Contract ORDER BY MonthlyCharges DESC) as rank_in_contract
    FROM customers
    WHERE Churn = 'Yes'
)
SELECT * FROM ranked_churners WHERE rank_in_contract <= 5;

-- 6. Revenue at risk by Contract type
SELECT Contract,SUM(MonthlyCharges) as revenue_at_risk
FROM customers WHERE Churn = 'Yes' GROUP BY Contract;