import streamlit as st
from core.database import init_db, query_df
st.set_page_config(page_title="إدارة العملاء",layout="wide")
init_db()
st.title("👥 إدارة العملاء")
df=query_df("SELECT customer_id,full_name,age,city,segment,join_date,monthly_income FROM customers ORDER BY customer_id")
q=st.text_input("ابحث بالاسم أو المدينة")
if q:
    df=df[df["full_name"].str.contains(q,case=False,na=False)|df["city"].str.contains(q,case=False,na=False)]
st.write(f"عدد النتائج: {len(df)}")
st.dataframe(df,use_container_width=True,hide_index=True)
st.download_button("تنزيل بيانات العملاء CSV",df.to_csv(index=False).encode("utf-8-sig"),"customers.csv","text/csv")
