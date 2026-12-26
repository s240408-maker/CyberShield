
import streamlit as st
from backend.url_detector import analyse_url

# Page configuration
st.set_page_config(
    page_title="CyberShield",
    page_icon="🛡️",
    layout="wide"
)

# Main heading
st.title("🛡️ CyberShield")
st.subheader("Intelligent Cyber Threat Detection and Early Warning System")

st.write("Welcome to your cybersecurity protection dashboard.")

st.divider()

# Phishing URL Detection
st.header("🔍 Phishing URL Detection")

st.write(
    "Enter a website URL below to check for suspicious characteristics."
)

# URL input
url = st.text_input(
    "Enter Website URL",
    placeholder="https://example.com"
)

# Scan button
if st.button("Scan URL"):

    if url.strip():

        result = analyse_url(url.strip())

        st.subheader("Scan Results")

        st.write("Risk Score:", result["score"])

        if result["risk"] == "High Risk":
            st.error("⚠️ High Risk URL")

        elif result["risk"] == "Medium Risk":
            st.warning("⚠️ Medium Risk URL")

        else:
            st.success("✅ Low Risk URL")

        st.write("Reasons:")

        if result["reasons"]:
            for reason in result["reasons"]:
                st.write("•", reason)
        else:
            st.write("No suspicious characteristics detected.")

    else:
        st.warning("Please enter a website URL.")
