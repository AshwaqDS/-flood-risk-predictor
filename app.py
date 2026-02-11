import streamlit as st
import pandas as pd
import pickle

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Flood Risk Prediction",
    page_icon="🌊",
    layout="wide"
)

# -----------------------------
# FEATURE ORDER (MUST MATCH TRAINING)
# -----------------------------
FEATURE_ORDER = [
    "MonsoonIntensity",
    "TopographyDrainage",
    "RiverManagement",
    "Deforestation",
    "Urbanization",
    "ClimateChange",
    "DamsQuality",
    "Siltation",
    "AgriculturalPractices",
    "Encroachments",
    "IneffectiveDisasterPreparedness",
    "DrainageSystems",
    "CoastalVulnerability",
    "Landslides",
    "Watersheds",
    "DeterioratingInfrastructure",
    "PopulationScore",
    "WetlandLoss",
    "InadequatePlanning",
    "PoliticalFactors"
]

# -----------------------------
# Load Model & Scaler
# -----------------------------
with open("flood_rf_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

# -----------------------------
# App Header
# -----------------------------
st.markdown("## 🌊 Flood Risk Prediction Dashboard")
st.write(
    "Predict flood risk using environmental, infrastructure, and human impact indicators."
)

st.divider()

# -----------------------------
# Sidebar Inputs
# -----------------------------
st.sidebar.header("🔧 Input Parameters")

def user_input():
    data = {
        "MonsoonIntensity": st.sidebar.slider("Monsoon Intensity", 0, 20, 5),
        "TopographyDrainage": st.sidebar.slider("Topography Drainage", 0, 20, 5),
        "RiverManagement": st.sidebar.slider("River Management", 0, 20, 5),
        "Deforestation": st.sidebar.slider("Deforestation", 0, 20, 5),
        "Urbanization": st.sidebar.slider("Urbanization", 0, 20, 5),
        "ClimateChange": st.sidebar.slider("Climate Change", 0, 20, 5),
        "DamsQuality": st.sidebar.slider("Dams Quality", 0, 20, 5),
        "Siltation": st.sidebar.slider("Siltation", 0, 20, 5),
        "AgriculturalPractices": st.sidebar.slider("Agricultural Practices", 0, 20, 5),
        "Encroachments": st.sidebar.slider("Encroachments", 0, 20, 5),
        "IneffectiveDisasterPreparedness": st.sidebar.slider("Disaster Preparedness", 0, 20, 5),
        "DrainageSystems": st.sidebar.slider("Drainage Systems", 0, 20, 5),
        "CoastalVulnerability": st.sidebar.slider("Coastal Vulnerability", 0, 20, 5),
        "Landslides": st.sidebar.slider("Landslides", 0, 20, 5),
        "Watersheds": st.sidebar.slider("Watersheds", 0, 20, 5),
        "DeterioratingInfrastructure": st.sidebar.slider("Infrastructure Condition", 0, 20, 5),
        "PopulationScore": st.sidebar.slider("Population Pressure", 0, 20, 5),
        "WetlandLoss": st.sidebar.slider("Wetland Loss", 0, 25, 5),
        "InadequatePlanning": st.sidebar.slider("Inadequate Planning", 0, 20, 5),
        "PoliticalFactors": st.sidebar.slider("Political Factors", 0, 20, 5),
    }
    return pd.DataFrame(data, index=[0])

input_df = user_input()

# -----------------------------
# Input Overview (Grouped Metrics)
# -----------------------------
st.markdown("### 📌 Input Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🌧️ Climate",
        round(input_df[
            ["MonsoonIntensity", "ClimateChange", "CoastalVulnerability"]
        ].mean(axis=1)[0], 2)
    )

with col2:
    st.metric(
        "🏗️ Infrastructure",
        round(input_df[
            ["DamsQuality", "DrainageSystems", "DeterioratingInfrastructure"]
        ].mean(axis=1)[0], 2)
    )

with col3:
    st.metric(
        "🌍 Environment",
        round(input_df[
            ["Deforestation", "WetlandLoss", "Siltation", "Watersheds"]
        ].mean(axis=1)[0], 2)
    )

with col4:
    st.metric(
        "👥 Human & Policy",
        round(input_df[
            ["Urbanization", "Encroachments", "PopulationScore",
             "PoliticalFactors", "InadequatePlanning"]
        ].mean(axis=1)[0], 2)
    )

# -----------------------------
# Optional Detailed Table
# -----------------------------
with st.expander("🔍 View Detailed Input Values"):
    st.dataframe(
        input_df.T.rename(columns={0: "Value"}),
        use_container_width=True
    )

st.divider()

# -----------------------------
# Prediction
# -----------------------------
if st.button("🚨 Predict Flood Risk"):

    # Ensure correct feature order
    input_df = input_df[FEATURE_ORDER]

    scaled_input = scaler.transform(input_df)
    prediction = model.predict(scaled_input)[0]

    st.markdown("### 🔍 Prediction Result")

    st.progress(min(prediction, 1.0))

    if prediction < 0.3:
        st.success(f"🟢 Low Flood Risk ({prediction:.2f})")
    elif prediction < 0.6:
        st.warning(f"🟡 Medium Flood Risk ({prediction:.2f})")
    else:
        st.error(f"🔴 High Flood Risk ({prediction:.2f})")
