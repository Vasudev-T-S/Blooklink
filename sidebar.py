import streamlit as st
from streamlit_option_menu import option_menu

def show_sidebar():
    if "username" not in st.session_state:
        st.session_state.username = None
    if "page" not in st.session_state:
        st.session_state.page = "Home"

    with st.sidebar:
        selected = option_menu(
            "🩸 BloodLink Menu",
            ["Home", "Register", "Request", "Messages", "Chat", "Login", "Logout"],
            icons=[
                "house",
                "person-plus",
                "search",
                "chat-dots",
                "chat-square-text",
                "box-arrow-in-right",
                "box-arrow-right",
            ],
            menu_icon="droplet",
            default_index=[
                "Home",
                "Register",
                "Request",
                "Messages",
                "Chat",
                "Login",
                "Logout",
            ].index(st.session_state.page),
            styles={
                "container": {"padding": "5px"},
                "icon": {"color": "red", "font-size": "18px"},
                "nav-link": {"font-size": "16px"},
                "nav-link-selected": {"background-color": "#FF4B4B"},
            },
        )

        st.markdown("---")
        st.caption(f"📍 Current page: {st.session_state.page}")

    page_map = {
        "Home": "pages/1_Home.py",
        "Register": "pages/2_Register.py",
        "Request": "pages/3_Request.py",
        "Messages": "pages/4_Messages.py",
        "Chat": "pages/5_Chat.py",
        "Login": "pages/6_Login.py",
    }

    if selected != st.session_state.page:
        st.session_state.page = selected
        if selected == "Logout":
            st.session_state.username = None
            st.switch_page("pages/6_Login.py")
        else:
            st.switch_page(page_map[selected])

    return st.session_state.page
