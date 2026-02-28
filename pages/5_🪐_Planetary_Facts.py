import streamlit as st
import random
import base64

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
    .content-box h1, .content-box h2, .content-box h3, .content-box p, .content-box li {{ color: white !important; }}
    </style>
    '''
    st.markdown(page_bg_img, unsafe_allow_html=True)

image_files = ['background1.jpg', 'background2.jpg', 'background3.jpg']
selected_image = random.choice(image_files)
set_background(selected_image)


# --- PLANETARY DATA ---
# This dictionary holds all the scientific data for our planets.
PLANET_DATA = {
    "Mercury": {"Gravity": 3.7, "Diameter": 4879, "Mass": "3.30e23 kg"},
    "Venus": {"Gravity": 8.87, "Diameter": 12104, "Mass": "4.87e24 kg"},
    "Earth": {"Gravity": 9.8, "Diameter": 12756, "Mass": "5.97e24 kg"},
    "Mars": {"Gravity": 3.71, "Diameter": 6792, "Mass": "6.42e23 kg"},
    "Jupiter": {"Gravity": 24.79, "Diameter": 142984, "Mass": "1.90e27 kg"},
    "Saturn": {"Gravity": 10.44, "Diameter": 120536, "Mass": "5.68e26 kg"},
    "Uranus": {"Gravity": 8.69, "Diameter": 51118, "Mass": "8.68e25 kg"},
    "Neptune": {"Gravity": 11.15, "Diameter": 49528, "Mass": "1.02e26 kg"},
}
EARTH_GRAVITY = 9.8 # m/s^2

# --- PAGE CONTENT ---
st.markdown("""
<div class="content-box">
    <h1>🪐 Planetary Fact Sheet & Weight Converter</h1>
    <p>Select a planet from the sidebar to view its key characteristics and calculate your weight on its surface!</p>
</div>
""", unsafe_allow_html=True)

# --- SIDEBAR CONTROLS ---
st.sidebar.header("Select a Planet")
selected_planet = st.sidebar.selectbox(
    "Choose a planet:",
    options=list(PLANET_DATA.keys())
)

# --- DISPLAY PLANETARY FACTS ---
st.header(f"Facts about {selected_planet}")

# Get the data for the chosen planet
planet_info = PLANET_DATA[selected_planet]

# Display the facts in metric boxes for a nice look
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Surface Gravity (m/s²)", f"{planet_info['Gravity']:.2f}")
with col2:
    st.metric("Diameter (km)", f"{planet_info['Diameter']:,}") # Adds commas to the number
with col3:
    st.metric("Mass", f"{planet_info['Mass']}")

st.markdown("---")

# --- WEIGHT CONVERTER TOOL ---
st.header("Your Weight on Other Worlds")

# Get user's weight on Earth
earth_weight = st.number_input(
    "Enter your weight on Earth (in kg):",
    min_value=1.0,
    value=70.0, # A default value
    step=1.0
)

# Calculate the weight on the selected planet
planet_gravity = planet_info['Gravity']
planet_weight = (earth_weight / EARTH_GRAVITY) * planet_gravity

st.success(f"On {selected_planet}, you would weigh approximately **{planet_weight:.2f} kg**!")