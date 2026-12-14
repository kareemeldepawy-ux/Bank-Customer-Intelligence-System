import pandas as pd
from core.analytics import customer_features, segment_customers, churn_risk_rules

def test_features_and_models():
    customers = pd.DataFrame([{"customer_id":1,"full_name":"عميل","city":"القاهرة","monthly_income":5000}])
    transactions = pd.DataFrame([{"transaction_id":1,"customer_id":1,"transaction_date":"2026-01-01","amount":100}])
    accounts = pd.DataFrame([{"account_id":1,"customer_id":1,"balance":2000}])
    f = customer_features(customers, transactions, accounts)
    assert len(f) == 1
    assert f.iloc[0]["transaction_count"] == 1
    s = segment_customers(f, 2)
    assert "cluster" in s.columns
    r = churn_risk_rules(f)
    assert "risk_level" in r.columns
