import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Login - Space Mission Hub",
    page_icon="🔐",
)

# --- LOGIN LOGIC ---
def check_password():
    """Returns `True` if the user had the correct password."""

    def password_entered():
        """Checks whether a password entered by the user is correct."""
        if st.session_state["password"] == st.secrets["password"]:
            st.session_state["password_correct"] = True
            del st.session_state["password"]  # Don't store password.
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        # First run, show input for password.
        st.text_input(
            "Password", type="password", on_change=password_entered, key="password"
        )
        return False
    elif not st.session_state["password_correct"]:
        # Password not correct, show input + error.
        st.text_input(
            "Password", type="password", on_change=password_entered, key="password"
        )
        st.error("😕 Password incorrect")
        return False
    else:
        # Password correct.
        return True
        
# --- PAGE CONTENT ---

st.title("🔐 Welcome to the Space Mission Hub")
st.write("Please enter the password to access the application.")

# We are using a simple password stored in Streamlit's secrets management.
# For local development, we create a .streamlit/secrets.toml file.
# For deployment, you would set this in the Streamlit Cloud dashboard.
if check_password():
    st.success("🎉 Login successful! Please navigate to a page on the left.")
    st.balloons()