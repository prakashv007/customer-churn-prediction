# Customer Churn Prediction & Retention Strategy

Analysed why telecom customers leave and built a machine learning model to predict which customers are most likely to churn next — enabling the business to act before customers leave.

---

## Business Problem

A telecom company is losing customers every month, costing **$1.67M in annual revenue**. Leadership needs to understand *why* customers churn and *who* is most at risk, so the retention team can intervene early.

---

## Tools Used

| Tool | Purpose |
|---|---|
| MySQL | Identify churn patterns across customer segments |
| Python (pandas, scikit-learn) | Build a churn prediction model |
| Power BI | Interactive dashboard for business stakeholders |

---

## Key Findings

1. **Month-to-month customers churn at 42.71%** — 15x higher than two-year contract customers (2.83%)
2. **New customers (0-12 months) churn at 47.44%** — over 3x higher than loyal customers (14.04%). 91% of new customers are on month-to-month contracts, meaning findings 1 and 2 largely describe the same high-risk group
3. **Electronic check payers churn at 45.29%** — 3x higher than customers on automatic payment methods
4. **86.9% of all revenue lost to churn** ($120,847/month) comes specifically from month-to-month customers
5. **ML model identifies individual at-risk customers** with 82% recall — catching 8 out of 10 real churners before they leave

---

## Recommendation

Target **new, month-to-month, electronic check customers** as the highest-priority retention segment. Specific actions:
- Incentivise contract upgrades (e.g., discount for switching from month-to-month to one-year)
- Push auto-pay enrollment at onboarding (reduces both churn risk and manual payment friction)
- Flag customers with >50% churn probability in the model output for proactive outreach

---

## Project Structure

```
churn-prediction-project/
├── data/
│   ├── raw/                  # Original Telco Customer Churn dataset (CSV)
│   └── Processed/            # Cleaned data + model predictions (churn_predictions.csv)
├── notebooks/
│   ├── loadData.py           # Loads raw CSV into MySQL database
│   └── prepareData.py        # Data cleaning, encoding, model training, predictions
├── power bi/
│   └── churn analysis.pbix   # Interactive Power BI dashboard
├── sql/
│   └── ChurnAnalysis.sql     # All SQL queries (cohort analysis, CTEs, window functions)
└── README.md
```

---

## How to Run

**SQL Analysis**
- Load data into MySQL first using the Python loader script
- Run queries in `sql/ChurnAnalysis.sql` against the `churn_analysis` database in MySQL Workbench

**Python Model**
```bash
pip install pandas sqlalchemy pymysql scikit-learn matplotlib seaborn
python notebooks/loadData.py
python notebooks/prepareData.py
```

**Power BI Dashboard**
- Open `power bi/churn analysis.pbix` in Power BI Desktop
- Refresh data if needed (update file paths in data source settings)

---

## Dataset

[Telco Customer Churn — Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)  
7,043 customers | 21 features | Binary churn label (Yes/No)

---

## Author

Prakash V | [LinkedIn](https://linkedin.com/in/prakash-v22) | B.Tech Information Technology