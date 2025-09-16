import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import main  # your main.py with forecast function

st.title("📊 Sales Forecasting Dashboard")

# Upload data
uploaded = st.file_uploader("Upload sales data (CSV/Excel)", type=["csv", "xlsx"],key="sales_upload")
if uploaded:
    try:
        if uploaded.name.endswith(".csv"):
            df = pd.read_csv(uploaded)
        else:
            df = pd.read_excel(uploaded, sheet_name=0)  # use first sheet by default
    except Exception as e:
        st.error(f"Error reading file: {e}")
        st.stop()

    st.subheader("Raw Data")
    st.dataframe(df.head())

    # Make sure required columns exist
    required_cols = ["Date", "Revenue", "Quantity", "Unit Price"]
    for col in required_cols:
        if col not in df.columns:
            st.error(f"Missing required column: {col}")
            st.stop()

    # Convert Date to datetime
    df["Date"] = pd.to_datetime(df["Date"])

    # Optionally, calculate Sales if not already in data
    if "Sales" not in df.columns:
        df["Sales"] = df["Quantity"] * df["Unit Price"]

    st.subheader("Forecast Results")
    forecast_df = main.forecast(df)  # make sure this returns Date + yhat

    st.dataframe(forecast_df.tail())

    # Plot historical Sales vs Forecast
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df["Date"], df["Sales"], label="Historical Sales", marker='o')
    ax.plot(forecast_df["Date"], forecast_df["yhat"], label="Forecast", marker='x')
    ax.set_xlabel("Date")
    ax.set_ylabel("Sales")
    ax.set_title("Sales Forecast")
    ax.legend()
    plt.xticks(rotation=45)
    st.pyplot(fig)