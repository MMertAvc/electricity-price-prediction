import streamlit as st
from tensorflow.keras.models import load_model
import numpy as np

# Load the trained model
try:
    model = load_model("electricity_price_model.h5")
except FileNotFoundError:
    st.error("Model file not found. Please ensure 'electricity_price_model.h5' is in the same directory.")

st.title("Electricity Price Prediction")

# Input features
st.sidebar.header("Input Features")
day = st.sidebar.number_input("Day", min_value=1, max_value=31, value=15)
month = st.sidebar.number_input("Month", min_value=1, max_value=12, value=6)
forecast_wind = st.sidebar.number_input("Forecast Wind Production", value=5000)
system_load = st.sidebar.number_input("System Load EA", value=70000)
smpea = st.sidebar.number_input("SMPEA", value=50)
ork_temp = st.sidebar.number_input("ORK Temperature", value=10)
ork_wind = st.sidebar.number_input("ORK Windspeed", value=5)
co2 = st.sidebar.number_input("CO2 Intensity", value=200)
actual_wind = st.sidebar.number_input("Actual Wind Production", value=4500)
system_load_ep2 = st.sidebar.number_input("System Load EP2", value=75000)

# Predict
if st.button("Predict Price"):
    input_data = np.array([[day, month, forecast_wind, system_load, smpea,
                            ork_temp, ork_wind, co2, actual_wind, system_load_ep2]])
    prediction = model.predict(input_data)
    st.write(f"**Predicted Electricity Price (SMPEP2):** ${prediction[0][0]:.2f}")
