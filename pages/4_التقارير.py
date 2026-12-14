import streamlit as st
from core.database import init_db,query_df
st.set_page_config(page_title="التقارير",layout="wide")
init_db()
st.title("📁 التقارير والتصدير")
for table in ["customers","accounts","transactions"]:
    df=query_df(f"SELECT * FROM {table}")
    st.subheader(table)
    st.write(f"السجلات: {len(df)}")
    st.download_button(f"تنزيل {table} CSV",df.to_csv(index=False).encode("utf-8-sig"),f"{table}.csv","text/csv",key=table)
