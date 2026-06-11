import pandas as pd
import streamlit as st
import plotly.express as px

# Page Configuration
st.set_page_config(page_title="Customer Churn Dashboard", layout="wide")

# Load Dataset
df = pd.read_csv("customer_churn_data.csv")

# Dashboard Title
st.title("Deep-Dive Analysis & Interactive Dashboard")

# -----------------------------
# KPI SECTION
# -----------------------------

total_customers = len(df)

# Example churn calculation
if 'Churn' in df.columns:
    churn_rate = (df['Churn'].value_counts().get('Yes', 0) / total_customers) * 100
else:
    churn_rate = 0

# Numeric Columns
numeric_cols = df.select_dtypes(include='number').columns

if len(numeric_cols) > 0:
    avg_value = df[numeric_cols[0]].mean()
else:
    avg_value = 0

# Display KPIs
col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", total_customers)
col2.metric("Churn Rate (%)", round(churn_rate, 2))
col3.metric("Average Value", round(avg_value, 2))

# -----------------------------
# INTERACTIVE FILTER
# -----------------------------

st.sidebar.header("Filter Data")

categorical_cols = df.select_dtypes(include='object').columns

if len(categorical_cols) > 0:
    selected_col = st.sidebar.selectbox(
        "Select Category",
        categorical_cols
    )

    selected_value = st.sidebar.selectbox(
        "Select Value",
        df[selected_col].unique()
    )

    filtered_df = df[df[selected_col] == selected_value]

else:
    filtered_df = df

# -----------------------------
# BAR CHART
# -----------------------------

st.subheader("Bar Chart")

if len(categorical_cols) > 0:
    bar_chart = px.bar(
        filtered_df,
        x=selected_col,
        title=f"{selected_col} Distribution"
    )

    st.plotly_chart(bar_chart, use_container_width=True)

# -----------------------------
# HISTOGRAM
# -----------------------------

st.subheader("Histogram")

if len(numeric_cols) > 0:
    hist_chart = px.histogram(
        filtered_df,
        x=numeric_cols[0],
        nbins=20,
        title=f"Distribution of {numeric_cols[0]}"
    )

    st.plotly_chart(hist_chart, use_container_width=True)

# -----------------------------
# SCATTER PLOT
# -----------------------------

st.subheader("Scatter Plot")

if len(numeric_cols) >= 2:
    scatter_chart = px.scatter(
        filtered_df,
        x=numeric_cols[0],
        y=numeric_cols[1],
        title=f"{numeric_cols[0]} vs {numeric_cols[1]}"
    )

    st.plotly_chart(scatter_chart, use_container_width=True)

# -----------------------------
# DATA TABLE
# -----------------------------

st.subheader("Dataset Preview")
st.dataframe(filtered_df.head(20))

st.success("Dashboard Loaded Successfully!")