
import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Page configuration
st.set_page_config(
    page_title="Crop Recommendation System",
    page_icon="🌱",
    layout="centered"
)

# Application title
st.title("🌱 Crop Recommendation System")

st.write(
    "Enter the soil and environmental details "
    "to find the most suitable crop."
)

# Input fields
N = st.number_input("Nitrogen (N)", min_value=0.0, step=1.0, value=90.0)

P = st.number_input("Phosphorus (P)", min_value=0.0, step=1.0, value=42.0)

K = st.number_input("Potassium (K)", min_value=0.0, step=1.0, value=43.0)

temperature = st.number_input("Temperature (°C)", step=0.1, value=25.0)

humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, step=0.1, value=80.0)

ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, step=0.1, value=6.5)

rainfall = st.number_input("Rainfall (mm)", min_value=0.0, step=1.0, value=200.0)

# Prediction button
if st.button("Recommend Crop"):

    input_data = np.array([[
        N, P, K, temperature,
        humidity, ph, rainfall
    ]])

    prediction = model.predict(input_data)

    st.success(
        f"Recommended Crop: {prediction[0].capitalize()}"
    )

