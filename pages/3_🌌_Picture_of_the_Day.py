import streamlit as st
import requests
import random
import base64
import json
from PIL import Image # Import the Image library to handle local images

# --- (Your background styling functions remain the same) ---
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

# --- NASA APOD API FUNCTION (WITH UPDATED FALLBACK LOGIC) ---
@st.cache_data
def get_apod_data():
    """
    Tries to fetch live data from NASA. If it fails, it loads the local backup.
    """
    api_key = st.secrets["nasa_api_key"]
    url = f"https://api.nasa.gov/planetary/apod?api_key={api_key}"
    
    try:
        # Try to connect with a 15-second timeout
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        st.success("Successfully fetched live data from NASA!")
        data = response.json()
        data['source'] = 'live'  # Add a flag to indicate live data
        return data
    except requests.exceptions.RequestException as e:
        # This block runs if the live request fails
        st.warning("Could not connect to live NASA API. Loading a saved backup image instead.")
        with open('apod_backup.json', 'r') as f:
            backup_data = json.load(f)
        backup_data['source'] = 'backup'  # Add a flag to indicate backup data
        return backup_data

# --- PAGE CONTENT (No changes needed here) ---
st.markdown("""
<div class="content-box">
    <h1>🌌 NASA's Astronomy Picture of the Day</h1>
    <p>This page connects to a live NASA API to bring you a new space image every day, complete with a detailed explanation from a professional astronomer.</p>
</div>
""", unsafe_allow_html=True)

apod_data = get_apod_data()

if apod_data:
    title = apod_data.get("title", "No Title Available")
    explanation = apod_data.get("explanation", "No explanation available.")
    
    st.markdown("---")
    with st.container():
        st.markdown(f'<div class="content-box"><h2>{title}</h2></div>', unsafe_allow_html=True)
        
        # --- NEW DISPLAY LOGIC ---
        # Check if the data is live from the API or from our local backup
        if apod_data.get('source') == 'live':
            image_url = apod_data.get("url")
            media_type = apod_data.get("media_type")
            if media_type == "image":
                st.image(image_url, caption=title)
            elif media_type == "video":
                st.video(image_url)
        else: # This block runs if the data is from our backup
            # Load the local rocket.jpg image file
            backup_image = Image.open('rocket.jpg')
            st.image(backup_image, caption=title)
            
        st.markdown(f'<div class="content-box"><p>{explanation}</p></div>', unsafe_allow_html=True)
else:
    st.error("A critical error occurred. Could not load live or backup data.")