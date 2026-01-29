import streamlit as st
import os
import json
folder_path = "gov_output"

st.header("Types of Information")
display_type = st.segmented_control("", ["Budget", "Compliance", "Political", "Public Service"], default="Budget")

if display_type == "Budget":
    for file_name in os.listdir(folder_path):
        if file_name.endswith(".json") and file_name.startswith("budget_"):
            file_path = os.path.join(folder_path, file_name)
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)  
            # Display it in Streamlit
            st.header(data["company"], divider=True)
            st.markdown(data["detailed_analysis"],width="stretch")
            expander = st.expander("Pros and Cons")
            with expander:
                pros_and_cons = st.columns(2)
                with pros_and_cons[0]:
                    tile = st.container(height=300)
                    tile.subheader("Red Flags", anchor=False) 
                    for flag in data["fiscal_red_flags"]: tile.write(f"- {flag}")
                with pros_and_cons[1]:
                    tile = st.container(height=300)
                    tile.subheader("Strengths", anchor=False) 
                    for flag in data["fiscal_strengths"]: tile.write(f"- {flag}")    
            st.write("**Comparative Analysis:** ", data["comparative_analysis"])
elif display_type == "Compliance":
    for file_name in os.listdir(folder_path):
        if file_name.endswith(".json") and file_name.startswith("compliance_"):
            file_path = os.path.join(folder_path, file_name)
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)  
            # Display it in Streamlit
            st.header(data["company"], divider=True)
            st.markdown(data["detailed_reasoning"],width="stretch")
            expander = st.expander("Pros and Cons")
            with expander:
                pros_and_cons = st.columns(2)
                with pros_and_cons[0]:
                    tile = st.container(height=300)
                    tile.subheader("Red Flags", anchor=False) 
                    for flag in data["compliance_red_flags"]: tile.write(f"- {flag}")
                with pros_and_cons[1]:
                    tile = st.container(height=300)
                    tile.subheader("Strengths", anchor=False) 
                    for flag in data["compliance_strengths"]: tile.write(f"- {flag}")
            st.write("**Permit Status Summary:** ", data["permit_status_summary"])
            st.write("**Regulatory Risk Timeline:** ", data["regulatory_risk_timeline"])
elif display_type == "Public Service":
    for file_name in os.listdir(folder_path):
        if file_name.endswith(".json") and file_name.startswith("public_"):
            file_path = os.path.join(folder_path, file_name)
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)  
            # Display it in Streamlit
            st.header(data["company"], divider=True)
            st.markdown(data["detailed_evaluation"],width="stretch")
            expander = st.expander("Pros and Cons")
            with expander:
                pros_and_cons = st.columns(2)
                with pros_and_cons[0]:
                    tile = st.container(height=300)
                    tile.subheader("Red Flags", anchor=False) 
                    for flag in data["public_service_red_flags"]: tile.write(f"- {flag}")
                with pros_and_cons[1]:
                    tile = st.container(height=300)
                    tile.subheader("Strengths", anchor=False) 
                    for flag in data["public_service_strengths"]: tile.write(f"- {flag}")   
            st.write("**Equity Assessment:** ", data["equity_assessment"])
elif display_type == "Political":
    for file_name in os.listdir(folder_path):
        if file_name.endswith(".json") and file_name.startswith("political_"):
            file_path = os.path.join(folder_path, file_name)
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)  
            # Display it in Streamlit
            st.header(data["company"], divider=True)
            st.markdown(data["detailed_analysis"],width="stretch")
            expander = st.expander("Pros and Cons")
            with expander:
                pros_and_cons = st.columns(2)
                with pros_and_cons[0]:
                    tile = st.container(height=300)
                    tile.subheader("Red Flags", anchor=False) 
                    for flag in data["political_governance_red_flags"]: tile.write(f"- {flag}")
                with pros_and_cons[1]:
                    tile = st.container(height=300)
                    tile.subheader("Strengths", anchor=False) 
                    for flag in data["political_governance_strengths"]: tile.write(f"- {flag}")   
            st.write("**Key Stakeholders:** ", data["key_political_stakeholders"])