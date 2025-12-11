import streamlit as st
import pandas as pd

def show_it_ops():
    st.title("IT Operations Service Desk")
    st.caption("Monitor open tickets, department performance, and trends in IT operations")

    #Sample Service Ticket Data

    data = pd.DataFrame({
        "Department": ["HR", "Finance", "Marketing", "IT"],
        "Open Tickets": [6, 8, 12, 4],
        "Resolved Tickets": [4, 15, 10, 7],
        "Avg Resolutions Time (hrs)": [4.2, 3.8, 5.1, 4.5]

    })
    #Metrics (columns)
    st.subheader("Key Metrics")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Open Tickets", data["Open Tickets"].sum())
    col2.metric("Avg Resolutions Time", f"{data['Avg Resolutions Time (hrs)'].mean():.1f} hrs")
    col3.metric("Total Resolved Tickets",data["Resolved Tickets"].sum()) 

    #filter by department
    selected_dept = st.selectbox("Select Department", data["Department"].unique())
    filtered_data = data[data["Department"] == selected_dept]

    st.subheader("Service Ticket Overview")
    st.dataframe(filtered_data)

    st.divider()

    #line chart - open tickets
    st.subheader("Open Tickets Trend")
    st.line_chart(data.set_index("Department")["Open Tickets"])

    #bar chart for resolved tickets
    st.subheader("Resolved Tickets by Department")
    st.bar_chart(data.set_index("Department")["Resolved Tickets"])
    
    st.divider()

    #User filtering
    st.subheader("Filter by Minimum Open Tickets")

    min_tickets = st.slider("Show departments with at least this number of open tickets:",
                            0, 15, 5)
    filtered_min = data[data["Open Tickets"] >= min_tickets]

    st.write(f"Departments with ≥ {min_tickets} open tickets:")
    st.dataframe(filtered_min)

    st.divider()

    #Ticket Resolution Action
    st.subheader("Resolve Ticket")

    dept = st.selectbox("Select department:", data["Department"])

    if st.button("Resolve 1 Ticket"):
        st.success(f"1 ticket resolved from {dept} department.")



