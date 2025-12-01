import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar

show_sidebar()
st.title("🔐 Login")

con, cu = get_connection()

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    cu.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    if cu.fetchone():
        st.session_state.username = username
        st.success("Login successful! Redirecting...")
        st.switch_page("pages/1_Home.py")
    else:
        st.error("Invalid credentials")
