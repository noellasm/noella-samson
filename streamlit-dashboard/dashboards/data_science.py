import streamlit as st
import pandas as pd

def show_data_science():
    st.title(" Data Science Dashboard")

     #------------------------
     # Sample Dataset
     #------------------------
    data = pd.DataFrame({
        "Month":["jan","feb","mar","apr","may","jun",],
        "Sales":[120, 150, 180, 200, 220, 250]
     })
    
    #metrics
    st.subheader("Key Metrics")

    col1, col2, col3 = st.columns(3)
    col1.metric("Best Accuracy", "91%")
    col2.metric("Models Trained", 4)
    col3.metric("Features Used", 18)
    #interactivity filter
    selected_month = st.selectbox(
        "Select Month",
        data["Month"].unique()
    )

    filtered_data = data[data["Month"] == selected_month]
    #displat filtered data
    st.subheader("Sales for selected month")
    st.dataframe(filtered_data)
    
    st.subheader("Sales Data Table")
    st.dataframe(data)

    st.divider()
    #-------------------------
    #Line Chart
    #-------------------------
    st.subheader("Sales Growth Over Time")
    st.line_chart(data.set_index("Month"))

    st.divider()

    #--------------------------
    #User input filters
    #--------------------------
    st.subheader("Predict Sales Increase")

    increase = st.slider("Expected % Increase", 0, 50, 10)

    #sales column name
    predicted = data["Sales"] * (1 + increase/100)

    st.write(f"Predicted sales with {increase}% increase:")
    
    #showing full table 
    result = pd.DataFrame({
        "Month": data["Month"],
        "Current Sales": data["Sales"],
        "Predicted Sales": predicted
    })
    st.dataframe(result)
    #chart
    st.subheader("Accuracy Comparison")
    st.bar_chart(data.set_index("Month")["Sales"])
