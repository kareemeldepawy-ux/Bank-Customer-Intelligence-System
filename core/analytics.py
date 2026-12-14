import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

def customer_features(customers, transactions, accounts):
    if customers.empty:
        return pd.DataFrame()
    tx = transactions.copy()
    if not tx.empty:
        tx["transaction_date"] = pd.to_datetime(tx["transaction_date"])
        ref = tx["transaction_date"].max()
        agg = tx.groupby("customer_id").agg(
            transaction_count=("transaction_id","count"),
            total_amount=("amount","sum"),
            avg_amount=("amount","mean"),
            last_activity=("transaction_date","max")
        ).reset_index()
        agg["days_since_last_tx"] = (ref - agg["last_activity"]).dt.days
        agg = agg.drop(columns=["last_activity"])
    else:
        agg = pd.DataFrame(columns=["customer_id","transaction_count","total_amount","avg_amount","days_since_last_tx"])
    ac = accounts.groupby("customer_id").agg(
        total_balance=("balance","sum"),
        account_count=("account_id","count")
    ).reset_index() if not accounts.empty else pd.DataFrame(columns=["customer_id","total_balance","account_count"])
    result = customers.merge(agg, on="customer_id", how="left").merge(ac,on="customer_id",how="left")
    for col in ["transaction_count","total_amount","avg_amount","days_since_last_tx","total_balance","account_count"]:
        result[col] = result[col].fillna(0)
    return result

def segment_customers(features, n_clusters=4):
    if features.empty:
        return features.assign(cluster=pd.Series(dtype=int))
    cols = ["transaction_count","total_amount","avg_amount","days_since_last_tx","total_balance"]
    x = features[cols].replace([np.inf,-np.inf],0).fillna(0)
    scaler = StandardScaler()
    scaled = scaler.fit_transform(x)
    k = max(1, min(int(n_clusters), len(features)))
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    out = features.copy()
    out["cluster"] = model.fit_predict(scaled)
    return out

def churn_risk_rules(features):
    # مؤشر توضيحي قائم على قواعد النشاط، وليس تشخيصاً أو قراراً ائتمانياً.
    out = features.copy()
    if out.empty:
        return out
    inactive = out["days_since_last_tx"].fillna(0)
    tx_count = out["transaction_count"].fillna(0)
    out["risk_score"] = np.clip((inactive / 180 * 65) + (np.where(tx_count < 3, 25, 0)), 0, 100).round(1)
    out["risk_level"] = pd.cut(out["risk_score"], bins=[-1,30,65,100], labels=["منخفض","متوسط","مرتفع"]).astype(str)
    return out
