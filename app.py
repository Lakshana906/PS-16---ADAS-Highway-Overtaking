
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from highway_simulator import simulate_highway
from sensor_fusion import sensor_fusion
from uncertainty_model import calculate_uncertainty
from risk_analyzer import analyze_risk

st.set_page_config(
    page_title="HighwayGuard AI",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 HighwayGuard AI")
st.subheader(
    "Real-Time ADAS for Safe Highway Overtaking Under Restricted Visibility"
)

st.caption("PS 16 | Developed by Keerthana T")

# Scenario selection
scenario = st.selectbox(
    "Select Highway Scenario",
    ["Normal", "Fog", "Rain", "Low Light", "Sensor Failure"]
)

occluded = st.checkbox(
    "Simulate Oncoming Vehicle Occlusion",
    value=(scenario == "Fog")
)

if st.button("Run ADAS Simulation"):

    highway = simulate_highway(scenario)

    fused = sensor_fusion(highway)

    uncertainty = calculate_uncertainty(
        highway,
        fused,
        occluded=occluded
    )

    risk = analyze_risk(
        highway,
        fused,
        uncertainty
    )

    st.divider()

    st.header("Highway Environment")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Ego Vehicle Speed",
        f'{highway["ego_vehicle"]["speed"]} km/h'
    )

    col2.metric(
        "Visibility",
        f'{highway["visibility"]}%'
    )

    col3.metric(
        "Camera Reliability",
        f'{highway["camera_reliability"] * 100:.0f}%'
    )

    st.header("Sensor Fusion Results")

    df = pd.DataFrame(fused)

    st.dataframe(
        df,
        use_container_width=True
    )

    st.header("Uncertainty Analysis")

    uncertainty_df = pd.DataFrame(uncertainty)

    st.dataframe(
        uncertainty_df,
        use_container_width=True
    )

    fig = go.Figure(
        data=[
            go.Bar(
                x=uncertainty_df["object"],
                y=uncertainty_df["confidence"] * 100,
                name="Confidence"
            )
        ]
    )

    fig.update_layout(
        title="Object Detection Confidence",
        yaxis_title="Confidence (%)",
        yaxis_range=[0, 100]
    )

    st.plotly_chart(fig, use_container_width=True)

    st.header("Overtaking Risk Assessment")

    if risk["risk"] == "HIGH":
        st.error(risk["recommendation"])

    elif risk["risk"] == "MEDIUM":
        st.warning(risk["recommendation"])

    else:
        st.success(risk["recommendation"])

    st.write("### Explainable Warnings")

    if risk["reasons"]:
        for reason in risk["reasons"]:
            st.write("⚠️", reason)
    else:
        st.write("No major simulated hazards identified.")

    st.info(
        "Educational simulation only. "
        "Not approved for real-world vehicle control or overtaking decisions."
    )

else:
    st.info("Select a scenario and click Run ADAS Simulation.")
