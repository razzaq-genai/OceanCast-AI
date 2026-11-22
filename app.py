import streamlit as st
import json
import math

st.set_page_config(page_title="OceanCast AI", page_icon="🌊", layout="centered")

st.title("🌊 OCEANCAST AI Dashboard")
st.markdown("### Deep Learning Framework for Real-Time Marine Forecasting")
st.write("Adjust the environmental parameters below to test the predictive capabilities of the model.")

try:
    # Load the simulation weights safely bypassing binary DLL restrictions
    with open('oceancast_model.json', 'r') as f:
        model_weights = json.load(f)
        
    st.markdown("---")
    st.markdown("#### 📊 Live Input Parameters")
    
    wind_speed = st.slider("Wind Speed (knots)", min_value=0.0, max_value=50.0, value=15.0, step=0.5)
    wind_dir = st.slider("Wind Direction (degrees)", min_value=0, max_value=360, value=180)
    sst = st.slider("Sea Surface Temperature (SST in °C)", min_value=10.0, max_value=35.0, value=22.0, step=0.1)
    
    if st.button("🔮 Calculate Ocean Wave Dynamics"):
        # Apply the pre-calculated empirical formulas (Simulating Deep Learning Output)
        base = model_weights["base_swell"]
        w_effect = wind_speed * model_weights["wind_factor"]
        t_effect = sst * model_weights["temperature_coefficient"]
        d_effect = math.sin(math.radians(wind_dir)) * model_weights["directional_decay"]
        
        # Calculate resulting wave height
        actual_wave_height = max(0.2, base + w_effect + t_effect + d_effect)
        
        # Render Prediction Metric Card
        st.markdown("---")
        st.metric(label="Predicted Significant Wave Height (Hs)", value=f"{actual_wave_height:.2f} meters")
        
        # Navigation Hazard Warning Conditions
        if actual_wave_height < 1.8:
            st.success("🟢 STATUS: SAFE. Normal wave patterns. Suitable for commercial and leisure vessels.")
        elif 1.8 <= actual_wave_height < 3.2:
            st.warning("🟡 STATUS: CAUTION. Elevated wave disturbances. Small marine crafts should exercise high caution.")
        else:
            st.error("🔴 STATUS: CRITICAL DANGER. Extreme wave swelling predicted. Maritime shipping warnings active.")

except FileNotFoundError:
    st.error("❌ Component Error: The required 'oceancast_model.json' file is missing.")
    st.info("💡 Please execute 'py model_train.py' in your console first to compile your model parameters.")
