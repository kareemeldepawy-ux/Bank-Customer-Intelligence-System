import streamlit as st
from core.database import init_db,query_df
from core.analytics import customer_features,churn_risk_rules
st.set_page_config(page_title="مخاطر العملاء",layout="wide")
init_db()
st.title("⚠️ مؤشر مخاطر عدم النشاط")
f=customer_features(query_df("SELECT * FROM customers"),query_df("SELECT * FROM transactions"),query_df("SELECT * FROM accounts"))
r=churn_risk_rules(f)
level=st.selectbox("مستوى المؤشر",["الكل","مرتفع","متوسط","منخفض"])
if level!="الكل": r=r[r["risk_level"]==level]
st.dataframe(r[["customer_id","full_name","city","transaction_count","days_since_last_tx","risk_score","risk_level"]].sort_values("risk_score",ascending=False),use_container_width=True)
st.caption("المؤشر مبسط وتوضيحي ولا يمثل نموذجاً تنبؤياً مدرباً على حالات فقدان عملاء حقيقية.")
