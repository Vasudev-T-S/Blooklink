import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar

show_sidebar()

try:
    con, cu = get_connection()
except Exception as e:
    st.error(f"⚠️ Database connection issue: {e}")
    con, cu = None, None

col_left, col_center, col_right = st.columns([1, 2, 1])

with col_center:
    if st.session_state.get("username"):
        st.markdown(
            f"""
            <div class="modern-card" style="text-align: center; padding: 2.5rem 1.5rem;">
                <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">🟢</div>
                <h2 style="color: #0F172A; margin-bottom: 0.25rem;">You are Logged In</h2>
                <p style="color: #64748B; margin-bottom: 1.5rem;">Signed in as <b>{st.session_state.username}</b></p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        col_act1, col_act2 = st.columns(2)
        with col_act1:
            if st.button("🏠 Go to Home", use_container_width=True, type="primary"):
                st.switch_page("pages/1_Home.py")
        with col_act2:
            if st.button("🚪 Log Out", use_container_width=True):
                st.session_state.username = None
                st.rerun()
    else:
        st.markdown(
            """
            <div style="text-align: center; margin-bottom: 1.5rem;">
                <div style="font-size: 2.8rem; margin-bottom: 0.25rem;">🩸</div>
                <h2 style="margin: 0; font-size: 2rem; font-weight: 800; color: #0F172A;">Welcome Back</h2>
                <p style="color: #64748B; font-size: 0.95rem; margin-top: 4px;">
                    Log in to connect with donors, submit requests, and message.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter your registered username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)
            submit = st.form_submit_button("Sign In 🔐", type="primary", use_container_width=True)

            if submit:
                if not username or not password:
                    st.warning("⚠️ Please provide both username and password.")
                elif cu is None:
                    st.error("Database unavailable. Please ensure MySQL is running.")
                else:
                    cu.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
                    if cu.fetchone():
                        st.session_state.username = username
                        st.success("✅ Login successful! Redirecting...")
                        st.switch_page("pages/1_Home.py")
                    else:
                        st.error("❌ Invalid username or password.")

        st.markdown("<div style='margin-top: 1.5rem; text-align: center;'></div>", unsafe_allow_html=True)
        st.caption("Don't have an account yet?")
        if st.button("❤️ Register as a New Donor", use_container_width=True):
            st.switch_page("pages/2_Register.py")

