import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar

show_sidebar()

st.markdown(
    """
    <div style="margin-bottom: 1.5rem;">
        <div class="badge-pill" style="background: #EFF6FF; color: #2563EB; border: 1px solid #BFDBFE;">
            🔍 EMERGENCY SEARCH
        </div>
        <h1 style="margin: 0; font-size: 2.2rem; font-weight: 800; color: #0F172A;">Find Blood Donors</h1>
        <p style="color: #64748B; font-size: 1rem; margin-top: 4px;">
            Search our verified database by blood group and connect with voluntary donors immediately.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

if "username" not in st.session_state or not st.session_state.username:
    st.markdown(
        """
        <div class="modern-card" style="border-left: 4px solid #E11D48; text-align: center; padding: 2rem;">
            <div style="font-size: 2rem;">🔐</div>
            <h3 style="margin: 0.5rem 0; color: #0F172A;">Authentication Required</h3>
            <p style="color: #64748B; margin-bottom: 1.5rem;">
                Please log in to your BloodLink account to search for donors and initiate direct chats.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("👉 Go to Login", type="primary", use_container_width=True):
        st.switch_page("pages/6_Login.py")
    st.stop()

try:
    con, cu = get_connection()
except Exception as e:
    st.error(f"⚠️ Database connection issue: {e}")
    con, cu = None, None

search_col1, search_col2 = st.columns([3, 1], vertical_alignment="bottom")

with search_col1:
    blood_group = st.selectbox(
        "Select Required Blood Group",
        options=["", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
        index=0,
        help="Select the exact blood group needed"
    )

with search_col2:
    search_clicked = st.button("🔎 Search Donors", type="primary", use_container_width=True)

if search_clicked:
    if not blood_group:
        st.warning("⚠️ Please select a blood group to search.")
    elif cu is None:
        st.error("Cannot query database. Please check your MySQL service.")
    else:
        cu.execute(
            "SELECT name, age, blood, contact, hcondition FROM donors WHERE blood = %s",
            (blood_group,),
        )
        donors = cu.fetchall()

        if not donors:
            st.markdown(
                f"""
                <div class="modern-card" style="text-align: center; padding: 2.5rem 1.5rem; margin-top: 1.5rem;">
                    <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">🩸</div>
                    <h3 style="color: #0F172A; margin-bottom: 0.5rem;">No active donors found for {blood_group}</h3>
                    <p style="color: #64748B; max-width: 500px; margin: 0 auto;">
                        There are currently no donors registered under blood group <b>{blood_group}</b>.
                        If this is an emergency, check compatible types like <b>O-</b> or reach out via emergency services.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(f"#### Found {len(donors)} matching donor(s):")
            st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)

            # Render donors in a 2-column grid
            for i in range(0, len(donors), 2):
                cols = st.columns(2)
                for j in range(2):
                    if i + j < len(donors):
                        name, age, blood, contact, hcondition = donors[i + j]
                        with cols[j]:
                            st.markdown(
                                f"""
                                <div class="modern-card">
                                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                                        <div>
                                            <div style="font-size: 1.25rem; font-weight: 800; color: #0F172A;">{name}</div>
                                            <div style="font-size: 0.8rem; color: #64748B;">Registered Voluntary Donor</div>
                                        </div>
                                        <div class="blood-badge">{blood}</div>
                                    </div>
                                    <div style="margin-bottom: 14px;">
                                        <span class="info-pill">🎂 {age} Years</span>
                                        <span class="info-pill">📞 {contact}</span>
                                        <span class="info-pill">🩺 {hcondition if hcondition else 'Good Health'}</span>
                                    </div>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )
                            if st.button(f"💬 Chat with {name}", key=f"chat_{name}_{i+j}", use_container_width=True):
                                st.session_state.chat_user = name
                                st.switch_page("pages/5_Chat.py")

