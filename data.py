import streamlit as st

import json
import os
import pandas as pd

folder_path = "gov_output"   # path to your JSON files

budget_records = []
compliance_records = []
pol_records = []
public_records = []



# Load all JSON files into a list of dicts
for filename in os.listdir(folder_path):
    filepath = os.path.join(folder_path, filename)
    if filename.startswith("budget_"):
        # --- Finance files ---
        with open(filepath, "r") as f:
            data = json.load(f)
            # Drop unnecessary keys
            for col in ["detailed_analysis", "fiscal_red_flags", "fiscal_strengths", "comparative_analysis"]:
                data.pop(col, None)
            budget_records.append(data)
    
    elif filename.startswith("compliance_"):
         with open(filepath, "r") as f:
            data = json.load(f)
            # Drop unnecessary keys
            for col in ["compliance_red_flags", "compliance_strengths", "permit_status_summary", "regulatory_risk_timeline", "detailed_reasoning"]:
                data.pop(col, None)            
            compliance_records.append(data)
    elif filename.startswith("political_"):
         with open(filepath, "r") as f:
            data = json.load(f)
            # Drop unnecessary keys
            for col in ["political_stability_assessment", "key_political_stakeholders", "political_governance_strengths", "political_governance_red_flags", "detailed_analysis", ]:
                data.pop(col, None)            
            pol_records.append(data)
    elif filename.startswith("public_"):
         with open(filepath, "r") as f:
            data = json.load(f)
            # Drop unnecessary keys
            for col in ["detailed_evaluation", "public_service_red_flags", "public_service_strengths", "equity_assessment" ]:
                data.pop(col, None)            
            public_records.append(data)
# Create DataFrames
st.session_state.df_budget = pd.DataFrame(budget_records)
st.session_state.df_compliance = pd.DataFrame(compliance_records)
st.session_state.df_pol = pd.DataFrame(pol_records)
st.session_state.df_public = pd.DataFrame(public_records)

df_budget = st.session_state.df_budget
df_compliance = st.session_state.df_compliance
df_pol = st.session_state.df_pol
df_public = st.session_state.df_public
st.header("Data")
st.subheader("Financial Data Findings", divider=True)
st.dataframe(df_budget)
st.subheader("Political Data Findings", divider=True)
st.dataframe(df_pol)
st.subheader("Compliance Data Findings", divider=True)
st.dataframe(df_compliance)
st.subheader("Public Service Data Findings", divider=True)
st.dataframe(df_public)