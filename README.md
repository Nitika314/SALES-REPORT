E-Commerce Sales Dashboard (Streamlit)

A simple interactive sales dashboard built using Streamlit, Pandas, Matplotlib, and SQLAlchemy. It connects to a SQL database and shows KPIs, top products, and monthly revenue trends.

🚀 Features

Date range filter

KPIs: Total Revenue, Total Orders, Average Order Value

Top 10 Products by Revenue (Bar Chart)

Monthly Revenue Trend (Line Chart)

Live database connection using SQLAlchemy

🛠 Tech Stack

Python

Streamlit

Pandas

Matplotlib

SQLAlchemy

MySQL / PostgreSQL / SQLite

🧱 Database Tables Required

orders
Column	Type
id	INT (PK)
order_date	DATE
total_amount	FLOAT
order_status	VARCHAR

order_details
Column	Type
id	INT
order_id	INT
product_id	INT
subtotal	FLOAT

products
Column	Type
id	INT
name	TEXT

📦 Install Dependencies
pip install -r requirements.txt


Sample requirements.txt:

streamlit
pandas
matplotlib
sqlalchemy
pymysql
python-dotenv

🔐 Set Database URL

Before running, set your database connection:

Windows (PowerShell):

setx DB_URL "mysql+pymysql://user:pass@localhost:3306/db_name"


Restart terminal after this.

▶ Run the App
streamlit run salesreport.py