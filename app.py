import streamlit as st

st.set_page_config(page_title="For You", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #000000; color: #6d7fb8; text-align: center; }
    header, footer, #MainMenu { visibility: hidden; }
    </style>
""", unsafe_allow_html=True)

st.markdown("### *5,736 spider lilies, beating sixty times a minute...*")
st.video("heart.mp4", loop=True, autoplay=True, muted=True)
