import streamlit as st
import pandas as pd
import plotly.express as px
from core.database import init_db, query_df
from core.analytics import customer_features, segment_customers, churn_risk_rules

st.set_page_config(page_title="ذكاء العملاء المصرفي", page_icon="🏦", layout="wide")
init_db()

st.title("🏦 نظام ذكاء وتحليل العملاء المصرفيين")
st.caption("Bank Customer Intelligence System | نسخة تعليمية ببيانات اصطناعية")
customers = query_df("SELECT * FROM customers")
transactions = query_df("SELECT * FROM transactions")
accounts = query_df("SELECT * FROM accounts")
features = customer_features(customers, transactions, accounts)
segmented = segment_customers(features)
risk = churn_risk_rules(features)

c1,c2,c3,c4 = st.columns(4)
c1.metric("إجمالي العملاء", f"{len(customers):,}")
c2.metric("الحسابات", f"{len(accounts):,}")
c3.metric("المعاملات", f"{len(transactions):,}")
c4.metric("إجمالي الأرصدة", f"{accounts['balance'].sum():,.0f}" if not accounts.empty else "0")

st.subheader("نظرة عامة")
left,right = st.columns(2)
with left:
    if not customers.empty:
        city_counts = customers.groupby("city").size().reset_index(name="عدد العملاء")
        st.plotly_chart(px.bar(city_counts,x="city",y="عدد العملاء",title="توزيع العملاء حسب المدينة"),use_container_width=True)
with right:
    if not segmented.empty:
        cluster_counts = segmented.groupby("cluster").size().reset_index(name="عدد العملاء")
        st.plotly_chart(px.pie(cluster_counts,names="cluster",values="عدد العملاء",title="شرائح العملاء المكتشفة"),use_container_width=True)

st.subheader("مؤشر مخاطر عدم النشاط")
if not risk.empty:
    st.plotly_chart(px.histogram(risk,x="risk_level",color="risk_level",title="توزيع مستويات المؤشر"),use_container_width=True)
    st.dataframe(risk[["customer_id","full_name","city","transaction_count","days_since_last_tx","risk_score","risk_level"]].sort_values("risk_score",ascending=False),use_container_width=True)
st.info("تنبيه: البيانات اصطناعية. مؤشر المخاطر إرشادي قائم على قواعد مبسطة ولا يُستخدم لاتخاذ قرارات مصرفية فعلية.")
