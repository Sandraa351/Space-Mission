import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Mission Data Analysis",
    page_icon="📊",
    layout="wide"
)

# --- LOAD DATA ---
@st.cache_data
def load_data():
    """Loads the cleaned dataset."""
    df = pd.read_csv('cleaned_space_missions.csv')
    return df

df = load_data()


# --- NEW: MAP ENCODED NUMBERS BACK TO TEXT LABELS FOR USER-FRIENDLY FILTERING ---
# Create dictionaries to map the numbers back to their original text.
# IMPORTANT: These mappings must exactly match how your LabelEncoder was trained in the notebook.
# You can verify this in your notebook. If they are different, update them here.
launch_vehicle_map = {
    0: 'Ariane 6',
    1: 'Falcon Heavy',
    2: 'SLS',
    3: 'Starship'
}

mission_type_map = {
    0: 'Colonization',
    1: 'Exploration',
    2: 'Mining',
    3: 'Research'
}

# Create new columns in the DataFrame with the human-readable names
df['Launch Vehicle Name'] = df['Launch Vehicle'].map(launch_vehicle_map)
df['Mission Type Name'] = df['Mission Type'].map(mission_type_map)


# --- SIDEBAR FILTERS (USING THE NEW TEXT COLUMNS) ---
st.sidebar.header("Filter Data")

# The multiselect widget now uses the human-readable 'Launch Vehicle Name' column.
selected_vehicle = st.sidebar.multiselect(
    'Filter by Launch Vehicle:',
    options=df['Launch Vehicle Name'].unique(),
    default=df['Launch Vehicle Name'].unique()
)

# This multiselect uses the human-readable 'Mission Type Name' column.
selected_type = st.sidebar.multiselect(
    'Filter by Mission Type:',
    options=df['Mission Type Name'].unique(),
    default=df['Mission Type Name'].unique()
)

# --- FILTERING LOGIC (ALSO USES THE NEW TEXT COLUMNS) ---
# This filters the DataFrame based on the user's text selections.
df_filtered = df[
    df['Launch Vehicle Name'].isin(selected_vehicle) &
    df['Mission Type Name'].isin(selected_type)
]


# --- PAGE TITLE ---
st.title("📊 Interactive Mission Data Analysis")
st.markdown("Use the filters on the left to explore the dataset in real-time.")
st.markdown("---")

# --- DISPLAY DATA (USING THE FILTERED DATAFRAME) ---
st.header("Filtered Mission Dataset")
# We can drop the old numerical columns before displaying to avoid confusion for the user
st.dataframe(df_filtered.drop(columns=['Launch Vehicle', 'Mission Type']))

st.markdown("---")

# --- CHARTS AND VISUALIZATIONS (USING THE FILTERED DATAFRAME) ---
st.header("Visual Insights")

# Check if the filtered dataframe is empty to avoid errors
if df_filtered.empty:
    st.warning("No data available for the selected filters.")
else:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Mission Count by Launch Vehicle")
        # The bar chart uses the new text column for its x-axis
        vehicle_counts = df_filtered['Launch Vehicle Name'].value_counts().reset_index()
        vehicle_counts.columns = ['Launch Vehicle', 'Number of Missions']
        fig1 = px.bar(vehicle_counts, x='Launch Vehicle', y='Number of Missions', color='Launch Vehicle', title="Missions per Vehicle")
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("Payload Weight vs. Mission Success")
        # The scatter plot can still use the new text column for coloring
        fig2 = px.scatter(df_filtered, x='Payload Weight (tons)', y='Mission Success (%)', 
                          color='Launch Vehicle Name', hover_data=['Mission Name'], title="Success Rate by Payload Weight")
        st.plotly_chart(fig2, use_container_width=True)