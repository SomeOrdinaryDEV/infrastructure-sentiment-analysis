import streamlit as st
import json
import os
import pandas as pd

st.set_page_config(layout="wide")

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
df_political = st.session_state.df_pol
df_public = st.session_state.df_public


st.title("Charts")
st.divider()


st.subheader("Budgetary Scores")
st.bar_chart(
    df_budget,
    x="company",
    y="fiscal_score",
    stack=True,
    x_label="Company",
    y_label="Fiscal Risk Score",
    color="company"
)

expander = st.expander("Show Financial Details")
with expander:
    st.subheader("Budget Variance (% over/under original budget)")
    st.bar_chart(
        df_budget,
        x="company",
        y="budget_variance_percentage",
        stack=True,
        x_label="Company",
        y_label="Budget Variance (%)",
        color="company",
        horizontal=True
    )

    st.subheader("Cost Efficiency Rating (vs Benchmarks)")
    st.bar_chart(
        df_budget[df_budget["cost_efficiency_rating"] != -1],
        x="company",
        y="cost_efficiency_rating",
        stack=True,
        x_label="Company",
        y_label="Cost Efficiency (1–100)",
        color="company",
        horizontal=True
    )

    st.subheader("Funding Sustainability Rating")
    st.bar_chart(
        df_budget[df_budget["funding_sustainability_rating"] != -1],
        x="company",
        y="funding_sustainability_rating",
        stack=True,
        x_label="Company",
        y_label="Funding Sustainability (1–100)",
        color="company",
        horizontal=True
    )

    st.subheader("Financial Transparency Score")
    st.bar_chart(
        df_budget[df_budget["financial_transparency_score"] != -1],
        x="company",
        y="financial_transparency_score",
        stack=True,
        x_label="Company",
        y_label="Transparency Score (1–100)",
        color="company",
        horizontal=True
    )

st.subheader("Compliance Scores")
st.bar_chart(
    df_compliance,
    x="company",
    y="compliance_score",
    stack=True,
    x_label="Company",
    y_label="Compliance Score",
    color="company"
)

expander = st.expander("Show Regulatory Details")
with expander:
    st.subheader("Environmental Compliance Rating")
    st.bar_chart(
        df_compliance[df_compliance["environmental_compliance_rating"] != -1],
        x="company",
        y="environmental_compliance_rating",
        stack=True,
        x_label="Company",
        y_label="Environmental Compliance (1–100)",
        color="company",
        horizontal=True
    )

    st.subheader("Safety Compliance Rating")
    st.bar_chart(
        df_compliance[df_compliance["safety_compliance_rating"] != -1],
        x="company",
        y="safety_compliance_rating",
        stack=True,
        x_label="Company",
        y_label="Safety Compliance (1–100)",
        color="company",
        horizontal=True
    )

    st.subheader("Accessibility Compliance Rating")
    st.bar_chart(
        df_compliance[df_compliance["accessibility_compliance_rating"] != -1],
        x="company",
        y="accessibility_compliance_rating",
        stack=True,
        x_label="Company",
        y_label="Accessibility Compliance (1–100)",
        color="company",
        horizontal=True
    )
st.subheader("Public Service Impact")
st.bar_chart(
    df_public,
    x="company",
    y="public_service_score",
    stack=True,
    x_label="Company",
    y_label="Public Service Score",
    color="company"
)

expander = st.expander("Show Service Delivery Details")
with expander:
    st.subheader("Usage Achievement Rate (% of projected usage)")
    st.bar_chart(
        df_public,
        x="company",
        y="usage_achievement_rate",
        stack=True,
        x_label="Company",
        y_label="Usage Achievement (%)",
        color="company",
        horizontal=True
    )

    st.subheader("Accessibility Score")
    st.bar_chart(
        df_public[df_public["accessibility_score"] != -1],
        x="company",
        y="accessibility_score",
        stack=True,
        x_label="Company",
        y_label="Accessibility (1–100)",
        color="company",
        horizontal=True
    )

    st.subheader("Employment Impact Score")
    st.bar_chart(
        df_public[df_public["employment_impact_score"] != -1],
        x="company",
        y="employment_impact_score",
        stack=True,
        x_label="Company",
        y_label="Employment Impact (1–100)",
        color="company",
        horizontal=True
    )

    st.subheader("Service Quality Rating")
    st.bar_chart(
        df_public[df_public["service_quality_rating"] != -1],
        x="company",
        y="service_quality_rating",
        stack=True,
        x_label="Company",
        y_label="Service Quality (1–100)",
        color="company",
        horizontal=True
    )

st.subheader("Political & Governance Risk")
st.bar_chart(
    df_political,
    x="company",
    y="political_governance_score",
    stack=True,
    x_label="Company",
    y_label="Political Governance Score",
    color="company"
)

expander = st.expander("Show Governance Details")
with expander:
    st.subheader("Legislative Support Score")
    st.bar_chart(
        df_political[df_political["legislative_support_score"] != -1],
        x="company",
        y="legislative_support_score",
        stack=True,
        x_label="Company",
        y_label="Legislative Support (1–100)",
        color="company",
        horizontal=True
    )

    st.subheader("Inter-Agency Coordination Rating")
    st.bar_chart(
        df_political[df_political["interagency_coordination_rating"] != -1],
        x="company",
        y="interagency_coordination_rating",
        stack=True,
        x_label="Company",
        y_label="Coordination Quality (1–100)",
        color="company",
        horizontal=True
    )

    st.subheader("Governance Transparency Score")
    st.bar_chart(
        df_political[df_political["governance_transparency_score"] != -1],
        x="company",
        y="governance_transparency_score",
        stack=True,
        x_label="Company",
        y_label="Transparency (1–100)",
        color="company",
        horizontal=True
    )
