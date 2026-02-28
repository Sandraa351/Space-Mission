import streamlit as st
import pandas as pd
import requests
import random
import base64
from datetime import datetime

# --- (Your consistent background styling functions) ---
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
        background-color: rgba(10, 10, 20, 0.85); padding: 30px; border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.2); margin-bottom: 20px;
    }}
    .content-box h1, .content-box h2, .content-box p, .content-box li {{ color: white !important; }}
    </style>
    '''
    st.markdown(page_bg_img, unsafe_allow_html=True)

image_files = ['background1.jpg', 'background2.jpg', 'background3.jpg']
selected_image = random.choice(image_files)
set_background(selected_image)

# --- LIVE ISS DATA API FUNCTION ---
# We cache the data for 10 seconds to avoid hitting the API too frequently.
@st.cache_data(ttl=10)
def get_iss_location():
    """Fetches the current latitude and longitude of the ISS."""
    url = "http://api.open-notify.org/iss-now.json"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        location = data['iss_position']
        return float(location['latitude']), float(location['longitude'])
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching ISS data: {e}")
        return None, None

# --- PAGE CONTENT ---
st.markdown("""
<div class="content-box">
    <h1>🛰️ Live International Space Station Tracker</h1>
    <p>This page shows the real-time position of the ISS as it orbits the Earth. The data is fetched from the Open Notify API.</p>
</div>
""", unsafe_allow_html=True)

# Fetch the location
lat, lon = get_iss_location()

if lat is not None and lon is not None:
    # Display the current time to show when the data was last fetched
    st.success(f"Latest position updated at: {datetime.now().strftime('%H:%M:%S')}")

    # Display the map
    st.subheader("Current Location on World Map")
    
    # st.map requires a DataFrame with specific column names: 'lat' and 'lon'
    iss_df = pd.DataFrame({'lat': [lat], 'lon': [lon]})
    st.map(iss_df, zoom=2)

    # Display the raw coordinates in metric boxes
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Current Latitude", f"{lat:.4f}°")
    with col2:
        st.metric("Current Longitude", f"{lon:.4f}°")
    
    st.info("The map position will automatically refresh every 10 seconds if you interact with the app. You can also press 'R' to force a refresh.")

else:
    st.warning("Could not fetch the live location of the ISS at this time.")