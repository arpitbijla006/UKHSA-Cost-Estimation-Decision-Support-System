import streamlit as st
import pandas as pd
from io import BytesIO

def render_reports(df, label):
    st.header("Reports and Export")
    st.caption("Exports include the selected environment label to preserve data provenance.")
    if df.empty:
        st.warning("No records to export.")
        return
    export_df = df.copy()
    export_df["workspace"] = label
    st.dataframe(export_df, use_container_width=True)
    csv = export_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download selected dataset (CSV)", csv, file_name=f"CEDS_{label.lower().replace(' ','_')}.csv", mime="text/csv")
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        export_df.to_excel(writer, index=False, sheet_name="Selected Data")
    st.download_button("Download selected dataset (Excel)", output.getvalue(),
                       file_name=f"CEDS_{label.lower().replace(' ','_')}.xlsx",
                       mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
