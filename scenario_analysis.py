import streamlit as st
import pandas as pd
import plotly.express as px
from utils.calculations import scenario_cost

def render_scenarios(df, label):
    st.header("Scenario Analysis")
    if df.empty or "cost_gbp" not in df.columns:
        st.warning("Load a cost record before running scenarios.")
        return
    costs = pd.to_numeric(df["cost_gbp"], errors="coerce").dropna()
    if costs.empty:
        st.warning("No numeric cost values.")
        return
    selected = st.selectbox("Select reference cost record", df.index, format_func=lambda i: f'{df.loc[i, "record_id"]} | {df.loc[i, "component"]}')
    baseline = float(df.loc[selected, "cost_gbp"])
    st.metric("Reference cost", f"£{baseline:,.2f}")
    st.caption("Default assumptions follow the dissertation's illustrative scenario table. They are not UKHSA forecasts.")
    scenarios = {"Low-cost": -5.0, "Baseline": 0.0, "Moderate-cost": 10.0, "High-cost": 20.0}
    custom = st.checkbox("Edit scenario assumptions")
    if custom:
        scenarios = {
            "Low-cost": st.number_input("Low-cost change (%)", value=-5.0),
            "Baseline": 0.0,
            "Moderate-cost": st.number_input("Moderate-cost change (%)", value=10.0),
            "High-cost": st.number_input("High-cost change (%)", value=20.0)
        }
    extra = st.number_input("Additional expenditure (£)", min_value=0.0, value=0.0, step=1000.0)
    result = pd.DataFrame([{"scenario": name, "change_percent": pct,
                            "estimated_cost_gbp": scenario_cost(baseline, pct, extra)}
                           for name, pct in scenarios.items()])
    st.dataframe(result.style.format({"change_percent":"{:.2f}%", "estimated_cost_gbp":"£{:,.2f}"}), use_container_width=True)
    fig = px.bar(result, x="scenario", y="estimated_cost_gbp", title="Illustrative scenario cost comparison")
    st.plotly_chart(fig, use_container_width=True)
    st.warning(f"{label}: scenario outputs are assumption-driven illustrations, not official programme forecasts.")
