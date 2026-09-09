import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar

st.set_page_config(page_title="BloodLink - Community Blood Network", page_icon="🩸", layout="wide")

try:
    con, cu = get_connection()
except Exception as e:
    con, cu = None, None

page = show_sidebar()

# Hero Section
st.markdown(
    """
    <div class="hero-banner">
        <div class="badge-pill">🩸 REAL-TIME COMMUNITY BLOOD NETWORK</div>
        <div class="hero-title">Connecting Donors, Saving Lives.</div>
        <div class="hero-sub">
            BloodLink bridges the critical gap between emergency blood requesters and voluntary donors nearby. 
            Fast, verified, and 100% community-driven.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Call to Action Buttons
cta1, cta2, cta3 = st.columns([1, 1, 2])
with cta1:
    if st.button("🔍 Find Blood Donors", use_container_width=True, type="primary"):
        st.switch_page("pages/3_Request.py")
with cta2:
    if st.button("❤️ Register as Donor", use_container_width=True):
        st.switch_page("pages/2_Register.py")

st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)

# 3 Feature Highlight Boxes
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(
        """
        <div class="feature-box">
            <div class="feature-icon">⚡</div>
            <div class="feature-title">Instant Matching</div>
            <div class="feature-desc">Search and filter active donors by blood type within seconds during emergencies.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        """
        <div class="feature-box">
            <div class="feature-icon">📍</div>
            <div class="feature-title">Geolocation Mapping</div>
            <div class="feature-desc">GPS-enabled registration helps requesters identify donors located nearest to hospitals.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col3:
    st.markdown(
        """
        <div class="feature-box">
            <div class="feature-icon">💬</div>
            <div class="feature-title">Direct Messaging</div>
            <div class="feature-desc">Built-in private chat system to coordinate donation time and location securely.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<div style='margin-top: 2.5rem;'></div>", unsafe_allow_html=True)

# Blood Compatibility Guide
st.markdown("### 🩸 Quick Blood Compatibility Reference")
st.markdown("Knowing compatibility is critical during emergency transfusions:")

compat_col1, compat_col2 = st.columns(2)
with compat_col1:
    st.markdown(
        """
        <div class="modern-card">
            <div style="font-weight: 700; color: #E11D48; font-size: 1.1rem; margin-bottom: 8px;">
                🔴 Universal Donors & Recipients
            </div>
            <p style="color: #475569; font-size: 0.95rem; line-height: 1.6;">
                • <b>O- Negative:</b> The Universal Red Cell Donor. Can donate to <i>any</i> blood type.<br>
                • <b>AB+ Positive:</b> The Universal Red Cell Recipient. Can receive from <i>all</i> blood types.<br>
                • <b>O+ Positive:</b> Most common blood type; can donate to O+, A+, B+, and AB+.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with compat_col2:
    st.markdown(
        """
        <div class="modern-card">
            <div style="font-weight: 700; color: #0F172A; font-size: 1.1rem; margin-bottom: 8px;">
                💡 Donor Eligibility Checklist
            </div>
            <p style="color: #475569; font-size: 0.95rem; line-height: 1.6;">
                ✓ Age between 18 and 65 years<br>
                ✓ Weight at least 50 kg (110 lbs)<br>
                ✓ Hemoglobin level above 12.5 g/dL<br>
                ✓ Minimum 3 months since last whole blood donation
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

