import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title("AI Research Agent")

# Generate Report Section
st.subheader("Generate Report")
topic = st.text_input("Enter research topic")

if st.button("Generate Report"):
    if topic:
        with st.spinner("Researching..."):
            response = requests.post(f"{BASE_URL}/research", json={"topic": topic})
            
            if response.status_code == 200:
                data = response.json()
                st.success("Report Generated!")
                
                st.subheader("Final Report")
                st.markdown(data["final_report"])
                
                st.subheader("Key Points")
                for point in data["key_points"]:
                    st.markdown(f"- {point}")
                
                st.subheader("Sources")
                for source in data["sources"]:
                    st.markdown(f"- {source}")
            else:
                st.error("Something went wrong. Please try again.")
    else:
        st.warning("Please enter a topic first.")

# Past Reports Section
st.divider()
st.subheader("Past Reports")

if st.button("Load Past Reports"):
    response = requests.get(f"{BASE_URL}/reports")
    
    if response.status_code == 200:
        reports = response.json()
        
        if reports:
            for report in reports:
                with st.expander(f"{report['topic']}"):
                    st.markdown(report["final_report"])
                    
                    st.subheader("Key Points")
                    for point in report["key_points"]:
                        st.markdown(f"- {point}")
                    
                    st.subheader("Sources")
                    for source in report["sources"]:
                        st.markdown(f"- {source}")
        else:
            st.info("No reports found.")
    else:
        st.error("Could not load reports.")