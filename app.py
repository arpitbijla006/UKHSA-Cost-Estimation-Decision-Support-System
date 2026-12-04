import streamlit as st
import pandas as pd
from pathlib import Path
from modules.dashboard import render_dashboard
from modules.data_management import render_data_management
from modules.cost_comparison import render_cost_comparison
from modules.scenario_analysis import render_scenarios
from modules.sensitivity_analysis import render_sensitivity
from modules.data_validation import render_validation
from modules.testing import render_testing
from modules.reports import render_reports

st.set_page_config(page_title="CEDS | Cost Decision Support", page_icon="📊", layout="wide")
st.title("CEDS")
st.caption("Cost Estimation and Decision-Support System | UKHSA Health Security Campus Programme")

DATA_DIR = Path(__file__).parent / "data"
official_path = DATA_DIR / "official_cost_data.csv"
synthetic_path = DATA_DIR / "synthetic_cost_data.csv"

@st.cache_data
def load_csv(path):
    return pd.read_csv(path)

official = load_csv(official_path) if official_path.exists() else pd.DataFrame()
synthetic = load_csv(synthetic_path) if synthetic_path.exists() else pd.DataFrame()

st.sidebar.header("Workspace")
dataset_choice = st.sidebar.radio(
    "Select data environment",
    ["Official data", "Synthetic data"],
    help="These environments are deliberately kept separate."
)
st.sidebar.info(
    "Official = reported evidence with source/verification metadata. "
    "Synthetic = illustrative values for demonstrating calculations."
)
data = official.copy() if dataset_choice == "Official data" else synthetic.copy()
st.session_state["active_dataset_name"] = dataset_choice
st.session_state["active_data"] = data

page = st.sidebar.selectbox(
    "Navigate",
    ["Overview Dashboard", "Financial Data", "Cost Comparison", "Scenario Analysis",
     "Sensitivity Analysis", "Data Validation", "Testing Centre", "Reports"]
)

if page == "Overview Dashboard":
    render_dashboard(data, dataset_choice)
elif page == "Financial Data":
    render_data_management(data, dataset_choice, DATA_DIR)
elif page == "Cost Comparison":
    render_cost_comparison(data, dataset_choice)
elif page == "Scenario Analysis":
    render_scenarios(data, dataset_choice)
elif page == "Sensitivity Analysis":
    render_sensitivity(data, dataset_choice)
elif page == "Data Validation":
    render_validation(data, dataset_choice)
elif page == "Testing Centre":
    render_testing()
elif page == "Reports":
    render_reports(data, dataset_choice)

st.divider()
st.caption("Research prototype only. Not an official UKHSA forecasting or financial decision system.")
