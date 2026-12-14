import streamlit as st
import plotly.express as px
from core.database import init_db, query_df
from core.analytics import customer_features,segment_customers
st.set_page_config(page_title="تحليل الشرائح",layout="wide")
init_db()
st.title("📊 تحليل شرائح العملاء")
n=st.slider("عدد الشرائح",2,8,4)
f=customer_features(query_df("SELECT * FROM customers"),query_df("SELECT * FROM transactions"),query_df("SELECT * FROM accounts"))
s=segment_customers(f,n)
if not s.empty:
    st.plotly_chart(px.scatter(s,x="total_amount",y="total_balance",color=s["cluster"].astype(str),hover_name="full_name",title="توزيع الشرائح"),use_container_width=True)
    st.dataframe(s.groupby("cluster")[["transaction_count","total_amount","total_balance","monthly_income"]].mean().round(2),use_container_width=True)
