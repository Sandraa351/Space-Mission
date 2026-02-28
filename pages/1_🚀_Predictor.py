import streamlit as st
import pandas as pd
import joblib
import base64
import random

# --- (All your background and CSS styling functions remain the same) ---
@st.cache_data
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_background(png_file):
    bin_str = get_base64_of_bin_file(png_file)
    page_bg_img = f'''
    <style>
    .stApp {{ background-image: url("data:image/jpeg;base64,{bin_str}"); background-size: cover; }}
    .content-box {{
        background-color: rgba(10, 10, 20, 0.75); padding: 30px; border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.2); margin-bottom: 20px;
    }}
    .content-box h1, .content-box p {{ color: white !important; }}
    </style>
    '''
    st.markdown(page_bg_img, unsafe_allow_html=True)

image_files = ['background1.jpg', 'background2.jpg', 'background3.jpg']
selected_image = random.choice(image_files)
set_background(selected_image)

# --- NEW: LOAD THE ADVANCED MODEL ---
@st.cache_resource
def load_advanced_model_and_encoder():
    # Load the new, more powerful model file
    model = joblib.load('mission_model_advanced.pkl')
    encoder = joblib.load('launch_vehicle_encoder.pkl') # The encoder is the same
    return model, encoder

model, launch_vehicle_encoder = load_advanced_model_and_encoder()

# --- INTERFACE ---
st.markdown("""
<div class="content-box">
    <h1>Advanced Mission Success Predictor</h1>
    <p>This predictor uses a powerful Random Forest model with multiple mission parameters for a more nuanced prediction.</p>
</div>
""", unsafe_allow_html=True)

# --- NEW: SIDEBAR WITH MORE INPUTS ---
st.sidebar.header('Enter Full Mission Parameters')

# Add sliders and inputs for all the new features
mission_duration = st.sidebar.slider('Mission Duration (years)', 1.0, 30.0, 15.0, 0.5)
mission_cost = st.sidebar.slider('Mission Cost (billion USD)', 10.0, 600.0, 250.0, 10.0)
scientific_yield = st.sidebar.slider('Scientific Yield (points)', 10.0, 100.0, 50.0, 1.0)
crew_size = st.sidebar.slider('Crew Size', 1, 100, 50, 1)
fuel_consumption = st.sidebar.slider('Fuel Consumption (tons)', 10.0, 5500.0, 2500.0, 100.0)
payload_weight = st.sidebar.slider('Payload Weight (tons)', 1.0, 150.0, 50.0, 1.0)
launch_vehicle_name = st.sidebar.selectbox('Select Launch Vehicle', ['Ariane 6', 'Falcon Heavy', 'SLS', 'Starship'])

# --- PREDICTION LOGIC (UPDATED FOR NEW FEATURES) ---
if st.sidebar.button('Predict Mission Success', type="primary"):
    encoded_vehicle = launch_vehicle_encoder.transform([launch_vehicle_name])
    
    # The DataFrame must have the exact same column names and order as the 'features' list in your notebook
    input_data = pd.DataFrame({
        'Mission Duration (years)': [mission_duration],
        'Mission Cost (billion USD)': [mission_cost],
        'Scientific Yield (points)': [scientific_yield],
        'Crew Size': [crew_size],
        'Fuel Consumption (tons)': [fuel_consumption],
        'Payload Weight (tons)': [payload_weight],
        'Launch Vehicle': encoded_vehicle
    })
    
    prediction = model.predict(input_data)
    predicted_success_rate = prediction[0] # Random Forest returns a 1D array, so we take the first element

    with st.container():
        st.markdown('<div class="content-box">', unsafe_allow_html=True)
        st.header('Prediction Result')
        st.metric("Predicted Success Rate", f"{predicted_success_rate:.2f} %")
        st.progress(int(predicted_success_rate) / 100)
        st.markdown('</div>', unsafe_allow_html=True)