
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="CyberShield",
    page_icon="🛡️",
    layout="wide"
)

# Application heading
st.title("🛡️ CyberShield")

st.subheader(
    "Intelligent Cyber Threat Detection "
    "and Early Warning System"
)

# Welcome message
st.write(
    "Welcome to CyberShield! "
    "Your intelligent cybersecurity assistant."
)

st.success("CyberShield application is running successfully!")

st.info(
    "Our mission is to detect suspicious activities "
    "and alert users about potential cyber threats."
)
