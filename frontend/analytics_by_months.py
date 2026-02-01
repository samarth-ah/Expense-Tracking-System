import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8000"


def analytics_months_tab():
    st.title("Monthly Expense Analytics")

    if st.button("Get Monthly Analytics"):
        response = requests.get(f"{API_URL}/monthly_summary/")
        response = response.json()

        if not response:
            st.warning("No data available")
            return

        # Convert API response to DataFrame
        df = pd.DataFrame(response)

        # Rename columns for display
        df = df.rename(columns={
            "month_name": "Month",
            "total": "Total Expense"
        })

        # Sort by month number (important!)
        df = df.sort_values(by="expense_month")

        # Calculate percentage
        total_sum = df["Total Expense"].sum()
        df["Percentage"] = (df["Total Expense"] / total_sum) * 100

        # Charts
        st.subheader("Expense Distribution by Month")
        st.bar_chart(
            data=df.set_index("Month")["Total Expense"],
            use_container_width=True
        )

        # Formatting
        df["Total Expense"] = df["Total Expense"].map("{:.2f}".format)
        df["Percentage"] = df["Percentage"].map("{:.2f}%".format)

        # Show table
        st.subheader("Monthly Expense Summary")
        st.table(df[["Month", "Total Expense", "Percentage"]])
