import streamlit as st
import pandas as pd
import pickle

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Amazon Sales Dashboard",
    layout="wide"
)

st.title("Amazon Sales Dashboard")


# ---------------- LOAD DATA ----------------

df = pd.read_csv("cleaned_amazon_sales.csv")

model = pickle.load(
    open("random_forest_model.pkl","rb")
)


# ---------------- DATA PREPARATION ----------------

df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month


# ---------------- KPI SECTION ----------------

total_sales = df["Amount"].sum()

total_orders = len(df)

top_category = (
    df.groupby("Category")["Amount"]
    .sum()
    .idxmax()
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Sales",
        f"₹{total_sales:,.0f}"
    )

with col2:
    st.metric(
        "Total Orders",
        total_orders
    )

with col3:
    st.metric(
        "Top Category",
        top_category
    )

st.write("---")


# ---------------- CHART SECTION ----------------

col4, col5 = st.columns(2)

# Top Products Chart
with col4:

    st.subheader("Top 10 Products")

    top_products = (
        df.groupby("SKU")["Amount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.bar_chart(top_products)


# Monthly Trend
with col5:

    st.subheader("Monthly Sales Trend")

    monthly_sales = (
        df.groupby("Month")["Amount"]
        .sum()
        .sort_index()
    )

    month_names = {
        3: "March",
        4: "April",
        5: "May",
        6: "June"
    }

    monthly_sales.index = (
        monthly_sales.index.map(month_names)
    )

    st.line_chart(monthly_sales)

st.write("---")


# ---------------- PREDICTION SECTION ----------------

st.subheader("Sales Prediction")

qty = st.number_input(
    "Quantity",
    min_value=1,
    value=1
)

month = st.number_input(
    "Month",
    min_value=1,
    max_value=12,
    value=4
)

day = st.number_input(
    "Day",
    min_value=1,
    max_value=31,
    value=15
)

category = st.number_input(
    "Category Encoded",
    value=1.0
)

size = st.number_input(
    "Size Encoded",
    value=2.0
)

status = st.number_input(
    "Status Encoded",
    value=0.0
)

sample = pd.DataFrame({

    'Qty':[qty],
    'Month':[month],
    'Day':[day],
    'Category_Encoded':[category],
    'Size_Encoded':[size],
    'Status_Encoded':[status]

})


if st.button("Predict Sales"):

    prediction = model.predict(sample)

    st.success(
        f"Predicted Sales Amount: ₹{prediction[0]:.2f}"
    )