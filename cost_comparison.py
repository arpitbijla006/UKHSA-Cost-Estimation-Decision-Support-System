import streamlit as st
import pandas as pd
from utils.calculations import absolute_difference, percentage_change, format_gbp

def render_cost_comparison(df, label):
    st.header("Cost Comparison")
    if df.empty or "cost_gbp" not in df.columns:
        st.warning("No cost records are available in this environment.")
        return
    usable = df.copy()
    usable["cost_gbp"] = pd.to_numeric(usable["cost_gbp"], errors="coerce")
    usable = usable.dropna(subset=["cost_gbp"])
    if usable.empty:
        st.warning("No numeric cost values are available.")
        return
    st.caption("Choose comparable records only. Confirm that scope, reporting period, price base and cost definition are aligned.")
    options = {f'{r.record_id} | {r.component} | {format_gbp(r.cost_gbp)}': i for i, r in usable.iterrows()}
    baseline_key = st.selectbox("Baseline record", list(options), key="baseline")
    revised_key = st.selectbox("Revised record", list(options), index=min(1, len(options)-1), key="revised")
    baseline = float(usable.loc[options[baseline_key], "cost_gbp"])
    revised = float(usable.loc[options[revised_key], "cost_gbp"])
    diff = absolute_difference(baseline, revised)
    pct = percentage_change(baseline, revised)
    a, b, c = st.columns(3)
    a.metric("Baseline", format_gbp(baseline))
    b.metric("Revised", format_gbp(revised))
    c.metric("Absolute difference", format_gbp(diff))
    st.metric("Percentage change", f"{pct:.2f}%" if pct is not None else "Undefined (baseline is zero)")
    st.write("**Interpretation:**", "Increase" if diff > 0 else "Decrease" if diff < 0 else "No change")
    st.dataframe(pd.DataFrame([{"baseline_record": baseline_key, "revised_record": revised_key,
                                "difference_gbp": diff, "percentage_change": pct}]), use_container_width=True)
    st.caption(f"Environment: {label}. Comparison results are only meaningful when the selected records are comparable.")
