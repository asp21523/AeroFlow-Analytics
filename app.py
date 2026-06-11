import streamlit as st
import pandas as pd
import plotly.express as px

from analysis import calculate_metrics

st.set_page_config(
    page_title="AeroFlow Analytics",
    layout="wide"
)

st.title("AeroFlow Analytics: Turbomachinery Performance Dashboard")

uploaded = st.file_uploader(
    "Upload CFD Data",
    type=["csv"]
)

if uploaded:
    df = pd.read_csv(uploaded)

    metrics = calculate_metrics(df)
    df = metrics["Updated DataFrame"]

    st.subheader("Raw Data with Calculated Parameters")
    st.dataframe(df)

    st.subheader("Performance Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Pressure Drop", metrics["Pressure Drop"])

    with col2:
        st.metric("Velocity Gain", metrics["Velocity Gain"])

    with col3:
        st.metric("Efficiency %", metrics["Efficiency"])

    with col4:
        st.metric("Pressure Ratio", metrics["Pressure Ratio"])

    col5, col6, col7, col8 = st.columns(4)

    with col5:
        st.metric("Inlet Mass Flow Rate", metrics["Inlet Mass Flow Rate"])

    with col6:
        st.metric("Outlet Mass Flow Rate", metrics["Outlet Mass Flow Rate"])

    with col7:
        st.metric("Max Dynamic Pressure", metrics["Max Dynamic Pressure"])

    with col8:
        st.metric("Min Total Pressure", metrics["Min Total Pressure"])

    st.subheader("Engineering Assessment")

    if metrics["Pressure Drop"] > 3000:
        st.warning("High static pressure drop detected.")
    else:
        st.success("Static pressure drop is within acceptable range.")

    if metrics["Pressure Ratio"] < 0.98:
        st.warning("Pressure ratio indicates significant pressure reduction across the flow path.")
    else:
        st.success("Pressure ratio remains close to inlet conditions.")

    if metrics["Efficiency"] > 20:
        st.success("Aerodynamic performance appears efficient based on velocity conversion.")
    else:
        st.warning("Efficiency may require optimization.")

    st.subheader("Static Pressure Distribution")

    fig_static = px.line(
        df,
        x="Position",
        y="StaticPressure",
        markers=True,
        title="Static Pressure Distribution Along Flow Path"
    )

    st.plotly_chart(fig_static, use_container_width=True)

    st.subheader("Dynamic Pressure Distribution")

    fig_dynamic = px.line(
        df,
        x="Position",
        y="DynamicPressure",
        markers=True,
        title="Dynamic Pressure Distribution Along Flow Path"
    )

    st.plotly_chart(fig_dynamic, use_container_width=True)

    st.subheader("Total Pressure Distribution")

    fig_total = px.line(
        df,
        x="Position",
        y="TotalPressure",
        markers=True,
        title="Total Pressure Distribution Along Flow Path"
    )

    st.plotly_chart(fig_total, use_container_width=True)

    st.subheader("Pressure Coefficient Distribution")

    fig_cp = px.line(
        df,
        x="Position",
        y="PressureCoefficient",
        markers=True,
        title="Pressure Coefficient Distribution"
    )

    st.plotly_chart(fig_cp, use_container_width=True)

    st.subheader("Mass Flow Rate Distribution")

    fig_mass = px.line(
        df,
        x="Position",
        y="MassFlowRate",
        markers=True,
        title="Mass Flow Rate Distribution Along Flow Path"
    )

    st.plotly_chart(fig_mass, use_container_width=True)

    report = f"""
AeroFlow Analytics Report

Pressure Drop: {metrics['Pressure Drop']}
Velocity Gain: {metrics['Velocity Gain']}
Efficiency: {metrics['Efficiency']} %
Pressure Ratio: {metrics['Pressure Ratio']}

Inlet Mass Flow Rate: {metrics['Inlet Mass Flow Rate']}
Outlet Mass Flow Rate: {metrics['Outlet Mass Flow Rate']}
Max Dynamic Pressure: {metrics['Max Dynamic Pressure']}
Min Total Pressure: {metrics['Min Total Pressure']}

Assessment:

{'High static pressure drop detected.' if metrics['Pressure Drop'] > 3000 else 'Static pressure drop acceptable.'}

{'Pressure ratio indicates significant pressure reduction.' if metrics['Pressure Ratio'] < 0.98 else 'Pressure ratio remains close to inlet conditions.'}

{'Aerodynamic performance appears efficient.' if metrics['Efficiency'] > 20 else 'Efficiency may require optimization.'}
"""

    st.download_button(
        label="Download Engineering Report",
        data=report,
        file_name="engineering_report.txt",
        mime="text/plain"
    )

else:
    st.info("Upload a CSV file to begin aerodynamic analysis.")


st.divider()

st.header("Baseline vs Candidate Design Comparison")

baseline_file = st.file_uploader(
    "Upload Baseline Design CSV",
    type=["csv"],
    key="baseline"
)

candidate_file = st.file_uploader(
    "Upload Candidate Design CSV",
    type=["csv"],
    key="candidate"
)

if baseline_file and candidate_file:

    baseline_df = pd.read_csv(baseline_file)
    candidate_df = pd.read_csv(candidate_file)

    baseline_metrics = calculate_metrics(baseline_df)
    candidate_metrics = calculate_metrics(candidate_df)

    comparison_df = pd.DataFrame({
        "Metric": [
            "Pressure Drop",
            "Velocity Gain",
            "Efficiency",
            "Pressure Ratio",
            "Inlet Mass Flow Rate",
            "Outlet Mass Flow Rate",
            "Max Dynamic Pressure"
        ],
        "Baseline": [
            baseline_metrics["Pressure Drop"],
            baseline_metrics["Velocity Gain"],
            baseline_metrics["Efficiency"],
            baseline_metrics["Pressure Ratio"],
            baseline_metrics["Inlet Mass Flow Rate"],
            baseline_metrics["Outlet Mass Flow Rate"],
            baseline_metrics["Max Dynamic Pressure"]
        ],
        "Candidate": [
            candidate_metrics["Pressure Drop"],
            candidate_metrics["Velocity Gain"],
            candidate_metrics["Efficiency"],
            candidate_metrics["Pressure Ratio"],
            candidate_metrics["Inlet Mass Flow Rate"],
            candidate_metrics["Outlet Mass Flow Rate"],
            candidate_metrics["Max Dynamic Pressure"]
        ],
        "Change": [
            candidate_metrics["Pressure Drop"] - baseline_metrics["Pressure Drop"],
            candidate_metrics["Velocity Gain"] - baseline_metrics["Velocity Gain"],
            candidate_metrics["Efficiency"] - baseline_metrics["Efficiency"],
            candidate_metrics["Pressure Ratio"] - baseline_metrics["Pressure Ratio"],
            candidate_metrics["Inlet Mass Flow Rate"] - baseline_metrics["Inlet Mass Flow Rate"],
            candidate_metrics["Outlet Mass Flow Rate"] - baseline_metrics["Outlet Mass Flow Rate"],
            candidate_metrics["Max Dynamic Pressure"] - baseline_metrics["Max Dynamic Pressure"]
        ]
    })

    st.subheader("Design Comparison Table")
    st.dataframe(comparison_df)

    st.subheader("Pressure Metrics Comparison")

    pressure_df = comparison_df[
        comparison_df["Metric"].isin([
            "Pressure Drop",
            "Max Dynamic Pressure"
        ])
    ]

    fig_pressure = px.bar(
        pressure_df,
        x="Metric",
        y=["Baseline", "Candidate"],
        barmode="group",
        title="Pressure Metrics Comparison"
    )

    st.plotly_chart(fig_pressure, use_container_width=True)

    st.subheader("Performance Metrics Comparison")

    performance_df = comparison_df[
        comparison_df["Metric"].isin([
            "Velocity Gain",
            "Efficiency",
            "Pressure Ratio",
            "Inlet Mass Flow Rate",
            "Outlet Mass Flow Rate"
        ])
    ]

    fig_perf = px.bar(
        performance_df,
        x="Metric",
        y=["Baseline", "Candidate"],
        barmode="group",
        title="Performance Metrics Comparison"
    )

    st.plotly_chart(fig_perf, use_container_width=True)

    efficiency_change = (
        candidate_metrics["Efficiency"]
        - baseline_metrics["Efficiency"]
    )

    pressure_loss_change = (
        candidate_metrics["Pressure Drop"]
        - baseline_metrics["Pressure Drop"]
    )

    st.subheader("Comparison Summary")

    if efficiency_change > 0:
        st.success(
            f"Candidate design improves efficiency by {round(efficiency_change, 2)} percentage points."
        )
    else:
        st.warning(
            f"Candidate design reduces efficiency by {round(abs(efficiency_change), 2)} percentage points."
        )

    if pressure_loss_change < 0:
        st.success(
            f"Candidate design reduces static pressure loss by {round(abs(pressure_loss_change), 2)} Pa."
        )
    else:
        st.warning(
            f"Candidate design increases static pressure loss by {round(pressure_loss_change, 2)} Pa."
        )
