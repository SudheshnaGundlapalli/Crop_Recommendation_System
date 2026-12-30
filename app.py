
import streamlit as st
import pickle
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Crop Recommendation System",
    page_icon="🌱",
    layout="centered"
)

# Load trained model
try:
    with open("model.pkl", "rb") as file:
        model = pickle.load(file)

except FileNotFoundError:
    st.error("Model file not found. Please train the model first.")
    st.stop()

# Application title
st.title("🌱 Crop Recommendation System")

st.write(
    "Find suitable crops for your farmland "
    "by providing a few simple details."
)

st.info(
    "Select your location, soil type, growing season "
    "and water availability to get a crop recommendation."
)

# Farmer input section
st.subheader("Enter Your Farm Details")

with st.form("crop_recommendation_form"):

    # Location
    st.markdown("### 📍 Location")

    location = st.selectbox(
        "Select your State",
        [
            "Andhra Pradesh",
            "Telangana",
            "Karnataka",
            "Tamil Nadu",
            "Maharashtra",
            "Uttar Pradesh",
            "Punjab",
            "Rajasthan",
            "Madhya Pradesh",
            "Odisha"
        ]
    )

    # Soil information
    st.markdown("### 🌱 Soil Information")

    soil_type = st.selectbox(
        "Select your Soil Type",
        [
            "Red Soil",
            "Black Soil",
            "Alluvial Soil",
            "Sandy Soil",
            "Laterite Soil"
        ]
    )

    # Season information
    st.markdown("### 🌦️ Growing Season")

    season = st.selectbox(
        "Select the Growing Season",
        [
            "mansooon",
            "winter",
            "summer"
            "autumn"
        ]
    )

    # Water availability
    st.markdown("### 💧 Water Availability")

    water_availability = st.selectbox(
        "Select Water Availability",
        [
            "Rain-fed",
            "Borewell",
            "Canal",
            "Limited"
        ]
    )

    # Prediction button
    submitted = st.form_submit_button(
        "🌾 Recommend Suitable Crop",
        use_container_width=True
    )

# Crop prediction
if submitted:

    input_data = pd.DataFrame(
        [[
            location,
            soil_type,
            season,
            water_availability
        ]],
        columns=[
            "location",
            "soil_type",
            "season",
            "water_availability"
        ]
    )

    prediction = model.predict(input_data)

    st.success(
        f"Recommended Crop: {prediction[0]}"
    )

    st.write(
        "This prediction is based on the details "
        "provided by you."
    )

    st.caption(
        "Please verify crop suitability with your "
        "local agricultural officer before cultivation."
    )
