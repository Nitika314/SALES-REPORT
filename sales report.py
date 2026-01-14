import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from sqlalchemy import create_engine

# -------------------------------
# DATABASE CONNECTION
# -------------------------------


@st.cache_resource
def get_engine():
    return create_engine(os.getenv("DB_URL"))

engine = get_engine()


# -------------------------------
# APP CONFIG
# -------------------------------
st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("📊 E-Commerce Sales Dashboard")

if st.button("🔄 Refresh Data"):
    st.rerun()

try:
    # -------------------------------
    # DATE FILTER
    # -------------------------------
    st.subheader("📅 Filter by Order Date")

    query_dates = """
    SELECT 
        MIN(order_date) AS min_date,
        MAX(order_date) AS max_date
    FROM orders
    """
    df_dates = pd.read_sql(query_dates, engine)

    start_date, end_date = st.date_input(
        "Select date range",
        value=(df_dates["min_date"][0], df_dates["max_date"][0])
    )

    # -------------------------------
    # KPI METRICS
    # -------------------------------
    query_kpis = """
    SELECT
        COUNT(id) AS total_orders,
        SUM(total_amount) AS total_revenue,
        AVG(total_amount) AS avg_order_value
    FROM orders
    WHERE order_status IN ('paid', 'delivered', 'shipped')
      AND order_date BETWEEN %(start)s AND %(end)s
    """

    df_kpi = pd.read_sql(
        query_kpis,
        engine,
        params={"start": start_date, "end": end_date}
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue (₹)",
        f"₹{df_kpi.loc[0, 'total_revenue']:,.2f}"
    )

    col2.metric(
        "Total Orders",
        int(df_kpi.loc[0, "total_orders"])
    )

    col3.metric(
        "Avg Order Value (₹)",
        f"₹{df_kpi.loc[0, 'avg_order_value']:,.2f}"
    )

    st.divider()

    col4, col5 = st.columns(2)

    # -------------------------------
    # TOP PRODUCTS BY REVENUE
    # -------------------------------
    with col4:
        query_top_products = """
        SELECT 
            p.name AS product_name,
            SUM(od.subtotal) AS revenue
        FROM order_details od
        JOIN products p ON od.product_id = p.id
        JOIN orders o ON od.order_id = o.id
        WHERE o.order_status IN ('paid', 'delivered', 'shipped')
          AND o.order_date BETWEEN %(start)s AND %(end)s
        GROUP BY p.name
        ORDER BY revenue DESC
        LIMIT 10
        """

        df_top = pd.read_sql(
            query_top_products,
            engine,
            params={"start": start_date, "end": end_date}
        )

        st.subheader("🏆 Top 10 Products by Revenue")
        fig, ax = plt.subplots()
        ax.barh(df_top["product_name"], df_top["revenue"])
        ax.set_xlabel("Revenue (₹)")
        ax.invert_yaxis()
        st.pyplot(fig)

    # -------------------------------
    # MONTHLY SALES TREND
    # -------------------------------
    with col5:
        query_monthly_sales = """
        SELECT 
            DATE_FORMAT(order_date, '%%Y-%%m') AS month,
            SUM(total_amount) AS monthly_revenue
        FROM orders
        WHERE order_status IN ('paid', 'delivered', 'shipped')
          AND order_date BETWEEN %(start)s AND %(end)s
        GROUP BY month
        ORDER BY month
        """

        df_monthly = pd.read_sql(
            query_monthly_sales,
            engine,
            params={"start": start_date, "end": end_date}
        )

        st.subheader("📈 Monthly Sales Trend")
        fig, ax = plt.subplots()
        ax.plot(df_monthly["month"], df_monthly["monthly_revenue"], marker="o")
        ax.set_ylabel("Revenue (₹)")
        plt.xticks(rotation=45)
        st.pyplot(fig)

except Exception as e:
    st.error(f"Error: {e}")
