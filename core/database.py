import os
from pathlib import Path
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///bank_customer_intelligence.db")
engine = create_engine(DATABASE_URL, pool_pre_ping=True, future=True)

SCHEMA = [
"""CREATE TABLE IF NOT EXISTS customers (
 customer_id INTEGER PRIMARY KEY,
 full_name VARCHAR(120) NOT NULL,
 age INTEGER,
 city VARCHAR(80),
 segment VARCHAR(40),
 join_date DATE,
 monthly_income FLOAT,
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)""",
"""CREATE TABLE IF NOT EXISTS accounts (
 account_id INTEGER PRIMARY KEY,
 customer_id INTEGER NOT NULL,
 account_type VARCHAR(40),
 balance FLOAT DEFAULT 0,
 status VARCHAR(20) DEFAULT 'active',
 FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
)""",
"""CREATE TABLE IF NOT EXISTS transactions (
 transaction_id INTEGER PRIMARY KEY,
 customer_id INTEGER NOT NULL,
 transaction_date DATE NOT NULL,
 transaction_type VARCHAR(30),
 amount FLOAT NOT NULL,
 channel VARCHAR(30),
 FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
)"""
]

def init_db():
    with engine.begin() as conn:
        for statement in SCHEMA:
            conn.execute(text(statement))
        count = conn.execute(text("SELECT COUNT(*) FROM customers")).scalar_one()
        if count == 0:
            seed_demo_data(conn)

def seed_demo_data(conn):
    # بيانات اصطناعية لأغراض التعليم والاختبار فقط وليست بيانات بنك حقيقية.
    import random
    from datetime import date, timedelta
    random.seed(42)
    cities = ["القاهرة", "الإسكندرية", "الجيزة", "المنصورة", "طنطا", "أسيوط"]
    types = ["إيداع", "سحب", "تحويل", "مشتريات"]
    channels = ["تطبيق الهاتف", "الإنترنت", "فرع", "ATM"]
    today = date.today()
    for cid in range(1, 501):
        name = f"عميل تجريبي {cid:03d}"
        age = random.randint(18, 70)
        city = random.choice(cities)
        segment = random.choice(["أفراد", "مميز", "شباب", "رواد أعمال"])
        joined = today - timedelta(days=random.randint(30, 2500))
        income = round(random.uniform(4000, 50000), 2)
        conn.execute(text("""INSERT INTO customers
          (customer_id,full_name,age,city,segment,join_date,monthly_income)
          VALUES (:id,:name,:age,:city,:segment,:joined,:income)"""),
          dict(id=cid,name=name,age=age,city=city,segment=segment,joined=joined,income=income))
        conn.execute(text("""INSERT INTO accounts
          (account_id,customer_id,account_type,balance,status)
          VALUES (:aid,:cid,:typ,:bal,'active')"""),
          dict(aid=cid,cid=cid,typ=random.choice(["جاري","توفير","استثمار"]),
               bal=round(random.uniform(500,150000),2)))
        n = random.randint(3, 18)
        for j in range(n):
            d = today - timedelta(days=random.randint(0, 365))
            amount = round(random.uniform(100, 12000), 2)
            conn.execute(text("""INSERT INTO transactions
              (transaction_id,customer_id,transaction_date,transaction_type,amount,channel)
              VALUES (:tid,:cid,:dt,:typ,:amount,:channel)"""),
              dict(tid=cid*100+j+1,cid=cid,dt=d,typ=random.choice(types),
                   amount=amount,channel=random.choice(channels)))

def query_df(sql, params=None):
    import pandas as pd
    with engine.connect() as conn:
        return pd.read_sql(text(sql), conn, params=params or {})
