import streamlit as st
import pandas as pd
import plotly.express as px

def render_dashboard(df, label):
    st.header("Overview Dashboard")
    st.subheader(f"{label} workspace")
    if df.empty:
        st.warning("No records are available in this data environment yet. Add or import records in Financial Data.")
        return
    numeric = pd.to_numeric(df.get("cost_gbp", pd.Series(dtype=float)), errors="coerce").dropna()
    c1, c2, c3 = st.columns(3)
    c1.metric("Records", len(df))
    c2.metric("Records with cost", len(numeric))
    c3.metric("Total listed value", f"£{numeric.sum():,.0f}" if len(numeric) else "Not available")
    st.caption("The total is a simple sum of listed records. It must not be interpreted as a programme total unless the records are additive and non-overlapping.")
    st.dataframe(df, use_container_width=True)
    if "component" in df.columns and "cost_gbp" in df.columns and len(numeric):
        chart_df = df.copy()
        chart_df["cost_gbp"] = pd.to_numeric(chart_df["cost_gbp"], errors="coerce")
        chart_df = chart_df.dropna(subset=["cost_gbp"])
        if not chart_df.empty:
            fig = px.bar(chart_df, x="component", y="cost_gbp", color="data_classification",
                         title="Listed cost values by component", hover_data=["source_reference"])
            st.plotly_chart(fig, use_container_width=True)
