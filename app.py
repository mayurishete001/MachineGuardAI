import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="MachineGuard AI",
    page_icon="⚙️",
    layout="wide"
)

# Title
st.title("⚙️ MachineGuard AI")
st.subheader("Predictive Maintenance Dashboard")

st.write(
    "Monitor machine health and predict possible machine failures."
)

# API URL
API_URL = "http://127.0.0.1:8000"

# Fetch predictions
try:
    response = requests.get(f"{API_URL}/predictions")
    predictions = response.json()

    if response.status_code == 200:

        if isinstance(predictions, list):

            total = len(predictions)

            failures = sum(
                1 for p in predictions
                if p["prediction"] == 1
            )

            normal = total - failures

            failure_rate = (
                (failures / total) * 100 if total > 0 else 0
            )

            # Dashboard metrics
            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Predictions", total)
            col2.metric("Machine Failures", failures)
            col3.metric("Normal Machines", normal)
            col4.metric("Failure Rate", f"{failure_rate:.2f}%")

        else:
            st.error("Unexpected API response format.")

    else:
        st.error("Unable to fetch predictions.")

except requests.exceptions.ConnectionError:
    st.error("FastAPI server is not running!")
st.divider()

st.subheader("📋 Prediction History")

if predictions:

    import pandas as pd

    df = pd.DataFrame(predictions)

    st.dataframe(
        df[
            [
                "id",
                "machine_type",
                "air_temperature",
                "process_temperature",
                "rotational_speed",
                "torque",
                "tool_wear",
                "status",
                "created_at"
            ]
        ],
        use_container_width=True
    )

else:
    st.info("No prediction records available.")    
st.divider()

st.subheader("📊 Machine Status Analysis")

if predictions:

    status_counts = df["status"].value_counts()

    st.bar_chart(status_counts)

else:
    st.info("No data available for chart.")    
st.divider()

st.subheader("🔍 Predict Machine Failure")

with st.form("prediction_form"):

    machine_type = st.selectbox(
        "Machine Type",
        ["L", "M", "H"]
    )

    col1, col2 = st.columns(2)

    with col1:
        air_temp = st.number_input(
            "Air Temperature [K]",
            value=298.1
        )

        process_temp = st.number_input(
            "Process Temperature [K]",
            value=308.6
        )

        rotational_speed = st.number_input(
            "Rotational Speed [rpm]",
            min_value=0,
            value=1500
        )

    with col2:
        torque = st.number_input(
            "Torque [Nm]",
            min_value=0.0,
            value=40.0
        )

        tool_wear = st.number_input(
            "Tool Wear [min]",
            min_value=0,
            value=10
        )

    submit = st.form_submit_button("Predict Machine Status")

    if submit:

        input_data = {
            "machine_type": machine_type,
            "air_temperature": air_temp,
            "process_temperature": process_temp,
            "rotational_speed": rotational_speed,
            "torque": torque,
            "tool_wear": tool_wear
        }

        try:
            response = requests.post(
                f"{API_URL}/predict",
                json=input_data
            )

            if response.status_code == 200:
                result = response.json()

                if result["prediction"] == 1:
                    st.error("⚠️ Machine Failure Predicted!")
                else:
                    st.success("✅ Machine is Normal")

                st.write("Prediction ID:", result["id"])

            else:
                st.error(response.text)

        except requests.exceptions.ConnectionError:
            st.error("FastAPI server is not running!")    