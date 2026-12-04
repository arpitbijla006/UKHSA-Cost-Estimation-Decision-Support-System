import streamlit as st
import pandas as pd
from utils.calculations import absolute_difference, percentage_change, scenario_cost

def render_testing():
    st.header("Testing Centre")
    st.write("Automated calculation checks based on the formulas specified in the dissertation.")
    tests = []
    # CAT01
    tests.append(("CAT01", "Absolute difference", absolute_difference(100, 115), 15))
    # CAT02
    tests.append(("CAT02", "Percentage change", percentage_change(100, 115), 15))
    # CAT03
    tests.append(("CAT03", "Scenario cost (+10%)", scenario_cost(100, 10), 110))
    # CAT04
    tests.append(("CAT04", "Cost reduction", absolute_difference(100, 95), -5))
    # CAT05
    tests.append(("CAT05", "Total of components", sum([10, 20, 30]), 60))
    results = []
    for test_id, name, actual, expected in tests:
        passed = abs(float(actual) - float(expected)) < 1e-8
        results.append({"Test ID": test_id, "Test": name, "Actual": actual,
                        "Expected": expected, "Status": "PASS" if passed else "FAIL"})
    result_df = pd.DataFrame(results)
    st.dataframe(result_df, use_container_width=True)
    passed = (result_df["Status"] == "PASS").sum()
    st.metric("Calculation tests passed", f"{passed}/{len(result_df)}")
    st.caption("These are controlled unit checks, not evidence of predictive accuracy or formal usability testing.")
    st.subheader("Manual scenario test")
    baseline = st.number_input("Baseline (£)", min_value=0.0, value=1000000.0)
    pct = st.number_input("Assumed change (%)", value=10.0)
    st.success(f"Expected scenario output: £{scenario_cost(baseline, pct):,.2f}")
