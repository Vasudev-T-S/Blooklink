import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar

st.set_page_config(page_title="BloodLink", page_icon="🩸", layout="wide")

con, cu = get_connection()
page = show_sidebar()

st.title("🩸 Welcome to BloodLink")
st.markdown("""
BloodLink is a community platform to **connect blood donors and requesters**.
Use the sidebar to navigate between pages.
""")
