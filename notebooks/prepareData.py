import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import numpy as np

df = pd.read_csv('data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv')
df["Churn"]=df["Churn"].map({"Yes":1,"No":0})
df['gender'] = df['gender'].map({'Male': 1, 'Female': 0})
df['Partner'] = df['Partner'].map({'Yes': 1, 'No': 0})
df['Dependents'] = df['Dependents'].map({'Yes': 1, 'No': 0})
df['PhoneService'] = df['PhoneService'].map({'Yes': 1, 'No': 0})
df['PaperlessBilling'] = df['PaperlessBilling'].map({'Yes': 1, 'No': 0})
df = pd.get_dummies(df, columns=['Contract', 'InternetService', 'PaymentMethod', 
                                   'MultipleLines', 'OnlineSecurity', 'OnlineBackup',
                                   'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies'])
df['TotalCharges'] = df['TotalCharges'].replace(' ', None)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'] = df['TotalCharges'].fillna(0)
customer_ids = df['customerID']  
df = df.drop('customerID', axis=1)  

x=df.drop("Churn",axis=1)
y=df["Churn"]

X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
model = LogisticRegression(max_iter=1000, class_weight='balanced')
model.fit(X_train_scaled, y_train)
y_pred = model.predict(X_test_scaled)


accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2%}")
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))


feature_importance = pd.DataFrame({
    'feature': X_train.columns,
    'importance': model.coef_[0]
})
feature_importance = feature_importance.sort_values('importance', key=abs, ascending=False)
churn_probabilities = model.predict_proba(X_test_scaled)[:, 1]
results = X_test.copy()
results['customerID'] = customer_ids.loc[X_test.index]
results['actual_churn'] = y_test
results['churn_probability'] = churn_probabilities
results['predicted_churn'] = model.predict(X_test_scaled)

results = results.sort_values('churn_probability', ascending=False)
results.to_csv('data/processed/churn_predictions.csv', index=False)
print("Saved predictions for", len(results), "customers")

