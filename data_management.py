import streamlit as st
import pandas as pd
from pathlib import Path

REQUIRED = ["record_id", "component", "cost_category", "cost_gbp", "reporting_period",
            "data_classification", "source_reference", "verification_status", "assumptions"]

def render_data_management(df, label, data_dir):
    st.header("Financial Data Management")
    st.write(f"Current environment: **{label}**")
    st.caption("Imports are validated against a common schema. Uploading does not automatically certify a record as official.")
    uploaded = st.file_uploader("Upload CSV file", type=["csv"], key=f"upload_{label}")
    if uploaded:
        try:
            incoming = pd.read_csv(uploaded)
            missing = [c for c in REQUIRED if c not in incoming.columns]
            if missing:
                st.error("Missing required columns: " + ", ".join(missing))
            else:
                st.success(f"CSV schema accepted: {len(incoming)} records.")
                st.dataframe(incoming, use_container_width=True)
                if st.button("Save uploaded records to this environment"):
                    filename = "official_cost_data.csv" if label == "Official data" else "synthetic_cost_data.csv"
                    target = Path(data_dir) / filename
                    incoming.to_csv(target, index=False)
                    st.cache_data.clear()
                    st.success(f"Saved to {target.name}. Refresh the application to reload.")
        except Exception as exc:
            st.error(f"Could not read CSV: {exc}")
    st.subheader("Current records")
    if df.empty:
        st.info("No records loaded.")
    else:
        st.dataframe(df, use_container_width=True)
    st.subheader("Required data fields")
    st.code(", ".join(REQUIRED))
    st.warning("For official records, retain the publication title, URL/page, reporting date, currency basis and scope notes in the source reference/assumptions fields.")
