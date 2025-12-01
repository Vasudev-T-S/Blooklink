import streamlit as st
from sidebar import show_sidebar

show_sidebar()
st.title("🏠 Home ")
st.write(f"Welcome to **BloodLink {st.session_state.username}**! A platform connecting donors and recipients in need.")
