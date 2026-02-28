import streamlit as st
import base64
import random
import pandas as pd

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Space Mission Hub",
    page_icon="🌌",
    layout="wide"
)

# --- BACKGROUND STYLING (No changes here) ---
@st.cache_data
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_background(png_file):
    bin_str = get_base64_of_bin_file(png_file)
    page_bg_img = f'''
    <style>
    .stApp {{
    background-image: url("data:image/jpeg;base64,{bin_str}");
    background-size: cover;
    }}
    </style>
    '''
    st.markdown(page_bg_img, unsafe_allow_html=True)

# --- CSS STYLING (No changes here) ---
st.markdown("""
<style>
.content-box {
    background-color: rgba(10, 10, 20, 0.75);
    padding: 30px;
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    margin-bottom: 20px;
    color: white;
}
.content-box h1, .content-box h2, .content-box h3, .content-box p {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# --- RANDOMLY CHOOSE AND APPLY BACKGROUND (No changes here) ---
image_files = ['background1.jpg', 'background2.jpg', 'background3.jpg']
selected_image = random.choice(image_files)
set_background(selected_image)

# --- HEADER SECTION (No changes here) ---
st.markdown("""
<div class="content-box">
    <h1>Welcome to the Space Mission Analysis Hub 🌌</h1>
    <p>Your one-stop dashboard for space mission prediction and analysis.</p>
</div>
""", unsafe_allow_html=True)

# --- DASHBOARD SECTION (No changes here) ---
st.markdown("---") # Visual separator
df = pd.read_csv('cleaned_space_missions.csv')
total_missions = len(df)
avg_cost = df['Mission Cost (billion USD)'].mean()
highest_success = df['Mission Success (%)'].max()
total_crew = df['Crew Size'].sum()
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Missions Analyzed", f"{total_missions}")
with col2:
    st.metric("Average Mission Cost", f"${avg_cost:.2f} B")
with col3:
    st.metric("Highest Achieved Success", f"{highest_success:.0f}%")
with col4:
    st.metric("Total Crew Transported", f"{int(total_crew)}")
st.markdown("---") # Another visual separator
# --- END OF DASHBOARD SECTION ---


# --- MAIN CONTENT (UPDATED TO TWO FLEXIBLE COLUMNS) ---
st.info("Select a page from the sidebar on the left to get started!")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="content-box">
        <h3>🚀 Mission Success Predictor</h3>
        <p>Use our advanced machine learning model to get a highly accurate success rate prediction for a hypothetical space mission.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="content-box">
        <h3>🌌 Picture of the Day</h3>
        <p>Connects to a live NASA API to display the Astronomy Picture of the Day, complete with a professional explanation.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="content-box">
        <h3>🪐 Planetary Facts</h3>
        <p>Explore key data about planets in our solar system and use the weight converter to see what you'd weigh on another world.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="content-box">
        <h3>📊 Mission Data Analysis</h3>
        <p>Visit the interactive dashboard to filter and explore the trends and relationships in our historical mission dataset.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="content-box">
        <h3>🛰️ Live ISS Tracker</h3>
        <p>See the real-time position of the International Space Station on a world map, updated every 10 seconds.</p>
    </div>
    """, unsafe_allow_html=True)