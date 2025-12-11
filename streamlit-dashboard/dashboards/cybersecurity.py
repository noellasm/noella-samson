import streamlit as st
import pandas as pd

def show_cybersecurity():
    st.title("Cybersecurity Threat Dashboard")

    #Sample Threat Dataset

    data = pd.DataFrame({
        "Threat": ["Phishing", "Ransomware", "DDoS", "Insider Attack"],
        "Severity (1-5)": [5, 4, 3, 2],
        "Status": ["Active", "Investigation", "Mitigated", "Monitoring"] 
    })
    #selecting filter
    selected_threat = st.selectbox(
        "Select Threat Type",
        data["Threat"].unique()
    )
    #filtering data based on selection 
    filtered_data = data[data["Threat"] == selected_threat]

    st.subheader("Threats Details")
    st.dataframe(filtered_data)

    st.subheader("Key Metrics")

    col1, col2, col3 = st.columns(3)
    col1.metric("Open Tickets", 23)
    col2.metric("Avg Response Time", "4.2 hrs")
    col3.metric("SLA Met", "92%")

    st.subheader("Threat Table")
    st.dataframe(data)

    st.divider()

    #Bar Chart
    st.subheader("Threat Severity Visualization")
    st.bar_chart(data.set_index("Threat")["Severity (1-5)"])

    st.divider()

    #User Input Filter
    st.subheader("Filter Threats by Severity")

    min_severity = st.slider("Minimum Severity", 1, 5, 3)

    filtered = data[data["Severity (1-5)"] >= min_severity]
    
    st.write(f"Showing threats with severity ≥ {min_severity}:")
    st.dataframe(filtered)

    st.divider()

    #action stimulation button
    st.subheader("Response Action")
    threat_choice = st.selectbox("Select a threat to respond to:", data["Threat"])
    if st.button("Mark as Resolved"):
        st.success(f"Threat '{threat_choice}' has been marked as resolved.")


