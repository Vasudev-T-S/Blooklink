import streamlit as st
from sidebar import show_sidebar

show_sidebar()

username_display = f", {st.session_state.username}" if st.session_state.get("username") else ""

st.markdown(
    f"""
    <div class="hero-banner">
        <div class="badge-pill">🏠 DASHBOARD OVERVIEW</div>
        <div class="hero-title">Welcome to BloodLink{username_display}!</div>
        <div class="hero-sub">
            Your community network to connect donors and recipients in need. 
            Choose an action below to get started immediately.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

cta1, cta2, cta3 = st.columns([1, 1, 2])
with cta1:
    if st.button("🔍 Search Donors", use_container_width=True, type="primary"):
        st.switch_page("pages/3_Request.py")
with cta2:
    if st.button("❤️ Register as Donor", use_container_width=True):
        st.switch_page("pages/2_Register.py")

st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(
        """
        <div class="feature-box">
            <div class="feature-icon">🩸</div>
            <div class="feature-title">Find Compatible Blood</div>
            <div class="feature-desc">Filter donors by exact blood group and contact them directly.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        """
        <div class="feature-box">
            <div class="feature-icon">📍</div>
            <div class="feature-title">Location Detection</div>
            <div class="feature-desc">Accurately identify donor locations to find the closest help in an emergency.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col3:
    st.markdown(
        """
        <div class="feature-box">
            <div class="feature-icon">💬</div>
            <div class="feature-title">Real-Time Messaging</div>
            <div class="feature-desc">Message potential donors securely inside the application.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

