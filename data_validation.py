import streamlit as st
import pandas as pd

def render_validation(df, label):
    st.header("Data Validation and Traceability")
    st.write(f"Environment: **{label}**")
    if df.empty:
        st.warning("No records to validate.")
        return
    required = ["record_id", "component", "cost_gbp", "reporting_period", "data_classification",
                "source_reference", "verification_status", "assumptions"]
    missing_cols = [c for c in required if c not in df.columns]
    if missing_cols:
        st.error("Missing columns: " + ", ".join(missing_cols))
        return
    missing = df[required].isna().sum()
    duplicate_ids = int(df["record_id"].duplicated().sum())
    invalid_costs = pd.to_numeric(df["cost_gbp"], errors="coerce").isna().sum()
    c1, c2, c3 = st.columns(3)
    c1.metric("Missing required values", int(missing.sum()))
    c2.metric("Duplicate record IDs", duplicate_ids)
    c3.metric("Invalid cost values", int(invalid_costs))
    report = pd.DataFrame({"field": missing.index, "missing_values": missing.values})
    st.subheader("Missing-value report")
    st.dataframe(report, use_container_width=True)
    st.subheader("Source traceability")
    st.dataframe(df[["record_id", "data_classification", "source_reference", "verification_status", "reporting_period"]], use_container_width=True)
    if label == "Official data":
        unverified = df["verification_status"].astype(str).str.contains("verify|pending|not verified", case=False, na=False).sum()
        st.warning(f"{unverified} official-environment record(s) require primary-source verification.")
