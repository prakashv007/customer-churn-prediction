import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv('data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv')

# Fix TotalCharges — some rows have blank strings instead of numbers
df['TotalCharges'] = df['TotalCharges'].replace(' ', None)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Connect to MySQL — replace YOUR_PASSWORD below with your actual MySQL root password
engine = create_engine('mysql+pymysql://root:Prakash@localhost/churn_analysis')

# Push to MySQL — replaces the table cleanly
df.to_sql('customers', engine, if_exists='replace', index=False)

print(f"Done! {len(df)} rows loaded.")