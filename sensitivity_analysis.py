import streamlit as st
import pandas as pd
import plotly.express as px
from utils.calculations import scenario_cost

def render_sensitivity(df, label):
    st.header("Cost Sensitivity Analysis")
    if df.empty or "cost_gbp" not in df.columns:
        st.warning("No reference cost available.")
        return
    numeric = pd.to_numeric(df["cost_gbp"], errors="coerce").dropna()
    if numeric.empty:
        st.warning("No numeric costs available.")
        return
    idx = st.selectbox("Reference record", df.index, format_func=lambda i: f'{df.loc[i, "record_id"]} | {df.loc[i, "component"]}')
    base = float(df.loc[idx, "cost_gbp"])
    inflation = st.slider("Inflation / cost pressure (%)", -20.0, 50.0, 5.0, 0.5)
    delay = st.slider("Delay-related additional cost (%)", 0.0, 30.0, 0.0, 0.5)
    other = st.number_input("Other additional expenditure (£)", min_value=0.0, value=0.0, step=1000.0)
    total_pct = inflation + delay
    estimated = scenario_cost(base, total_pct, other)
    c1, c2, c3 = st.columns(3)
    c1.metric("Reference cost", f"£{base:,.2f}")
    c2.metric("Combined percentage assumption", f"{total_pct:.1f}%")
    c3.metric("Sensitivity result", f"£{estimated:,.2f}", f"£{estimated-base:,.2f}")
    values = [scenario_cost(base, p, other) for p in range(-20, 51, 5)]
    curve = pd.DataFrame({"Cost pressure (%)": list(range(-20, 51, 5)), "Estimated cost (£)": values})
    fig = px.line(curve, x="Cost pressure (%)", y="Estimated cost (£)", markers=True, title="Cost sensitivity curve")
    st.plotly_chart(fig, use_container_width=True)
    st.caption(f"Illustrative sensitivity analysis in the {label.lower()} environment. Inputs are not verified programme assumptions.")
