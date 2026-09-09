import streamlit as st
from streamlit_option_menu import option_menu

def inject_modern_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        /* Base Typography */
        html, body, [class*="css"], [class*="st-"] {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
        }

        /* Hero Banner Container */
        .hero-banner {
            background: linear-gradient(135deg, #0F172A 0%, #1E293B 40%, #B91C1C 100%);
            padding: 2.5rem 2rem;
            border-radius: 20px;
            color: #FFFFFF;
            margin-bottom: 2rem;
            box-shadow: 0 12px 30px -5px rgba(185, 28, 28, 0.25);
            position: relative;
        }

        .hero-title {
            font-size: 2.3rem;
            font-weight: 800;
            color: #FFFFFF !important;
            margin-bottom: 0.5rem;
            letter-spacing: -0.02em;
        }

        .hero-sub {
            font-size: 1.05rem;
            color: #E2E8F0;
            line-height: 1.6;
        }

        .badge-pill {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: rgba(255, 255, 255, 0.15);
            backdrop-filter: blur(10px);
            color: #FFFFFF;
            padding: 5px 14px;
            border-radius: 9999px;
            font-size: 0.82rem;
            font-weight: 600;
            margin-bottom: 1rem;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }

        /* Modern Cards */
        .modern-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 1.5rem;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
            transition: all 0.25s ease;
            margin-bottom: 1.25rem;
        }

        .modern-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 24px rgba(225, 29, 72, 0.12);
            border-color: #FECDD3;
        }

        .blood-badge {
            background: #FFE4E6;
            color: #E11D48;
            font-weight: 800;
            font-size: 1.35rem;
            padding: 8px 16px;
            border-radius: 14px;
            display: inline-flex;
            align-items: center;
            border: 1px solid #FDA4AF;
        }

        .info-pill {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: #F1F5F9;
            color: #334155;
            padding: 5px 12px;
            border-radius: 8px;
            font-size: 0.85rem;
            font-weight: 500;
            margin-right: 6px;
            margin-bottom: 6px;
        }

        /* Feature Boxes */
        .feature-box {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 1.5rem;
            text-align: center;
            box-shadow: 0 2px 10px rgba(0,0,0,0.03);
            transition: all 0.2s ease;
            height: 100%;
        }

        .feature-box:hover {
            border-color: #E11D48;
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(225, 29, 72, 0.08);
        }

        /* Sidebar Custom Card */
        .sidebar-user-card {
            background: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 12px;
            margin-bottom: 12px;
        }

        /* Clean Streamlit Buttons */
        .stButton > button {
            border-radius: 12px !important;
            font-weight: 600 !important;
            padding: 0.55rem 1.25rem !important;
            transition: all 0.2s ease !important;
            border: 1px solid transparent !important;
        }

        .stButton > button:hover {
            transform: translateY(-1px) !important;
            box-shadow: 0 4px 14px rgba(225, 29, 72, 0.2) !important;
        }

        /* Modern Inputs */
        .stTextInput > div > div > input, .stSelectbox > div > div {
            border-radius: 10px !important;
            border: 1px solid #CBD5E1 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

def show_sidebar():
    inject_modern_css()

    if "username" not in st.session_state:
        st.session_state.username = None
    if "page" not in st.session_state:
        st.session_state.page = "Home"

    with st.sidebar:
        st.markdown(
            """
            <div style="text-align: center; padding: 12px 0 20px 0;">
                <div style="font-size: 2.2rem; line-height: 1;">🩸</div>
                <div style="font-size: 1.35rem; font-weight: 800; color: #E11D48; letter-spacing: -0.02em;">BloodLink</div>
                <div style="font-size: 0.78rem; color: #64748B; font-weight: 500;">Community Donor Network</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.session_state.username:
            st.markdown(
                f"""
                <div class="sidebar-user-card">
                    <div style="font-size: 0.75rem; color: #64748B; font-weight: 600; text-transform: uppercase;">Active User</div>
                    <div style="font-size: 0.95rem; font-weight: 700; color: #0F172A; display: flex; align-items: center; gap: 6px;">
                        <span style="height: 8px; width: 8px; background: #22C55E; border-radius: 50%; display: inline-block;"></span>
                        {st.session_state.username}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div class="sidebar-user-card">
                    <div style="font-size: 0.75rem; color: #64748B; font-weight: 600; text-transform: uppercase;">Status</div>
                    <div style="font-size: 0.9rem; font-weight: 600; color: #64748B;">👤 Guest Mode</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        selected = option_menu(
            menu_title=None,
            options=["Home", "Register", "Request", "Messages", "Chat", "Login", "Logout"],
            icons=[
                "house-door-fill",
                "person-plus-fill",
                "search-heart",
                "envelope-fill",
                "chat-dots-fill",
                "box-arrow-in-right",
                "box-arrow-right",
            ],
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
                "container": {"padding": "4px", "background-color": "transparent"},
                "icon": {"color": "#E11D48", "font-size": "16px"},
                "nav-link": {
                    "font-size": "14px",
                    "font-weight": "500",
                    "text-align": "left",
                    "margin": "3px 0",
                    "border-radius": "10px",
                    "--hover-color": "#FFE4E6",
                },
                "nav-link-selected": {
                    "background": "linear-gradient(135deg, #E11D48 0%, #BE123C 100%)",
                    "color": "#FFFFFF",
                    "font-weight": "600",
                    "box-shadow": "0 4px 12px rgba(225, 29, 72, 0.25)",
                },
            },
        )

        st.markdown("<div style='margin-top: 30px;'></div>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="background: #FEF2F2; border: 1px solid #FCA5A5; border-radius: 12px; padding: 12px; text-align: center;">
                <div style="font-size: 0.75rem; font-weight: 700; color: #991B1B;">🚨 24/7 EMERGENCY</div>
                <div style="font-size: 0.95rem; font-weight: 800; color: #DC2626; margin-top: 2px;">Dial 108 / 112</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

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

