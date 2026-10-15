import streamlit as st

st.title("Simple Sales Dashboard")
st.write("View monthly sales for January to April.")

months = ["January", "February", "March", "April"]

sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000
}

selected_month = st.selectbox("Select a month", months)

st.metric("Sales in " + selected_month, sales[selected_month])

st.write("Monthly Sales Bar Chart")
st.bar_chart(list(sales.values()))
