import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar

show_sidebar()

st.markdown(
    """
    <div style="margin-bottom: 1.5rem;">
        <div class="badge-pill" style="background: #FEF3C7; color: #D97706; border: 1px solid #FDE68A;">
            📬 INCOMING MESSAGES
        </div>
        <h1 style="margin: 0; font-size: 2.2rem; font-weight: 800; color: #0F172A;">Your Inbox</h1>
        <p style="color: #64748B; font-size: 1rem; margin-top: 4px;">
            Review incoming requests and messages from members of the BloodLink community.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

user = st.session_state.get("username")

if not user:
    st.markdown(
        """
        <div class="modern-card" style="border-left: 4px solid #E11D48; text-align: center; padding: 2rem;">
            <div style="font-size: 2rem;">🔐</div>
            <h3 style="margin: 0.5rem 0; color: #0F172A;">Authentication Required</h3>
            <p style="color: #64748B;">Please log in to view your private messages.</p>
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

if cu:
    cu.execute("SELECT sender, message, date FROM messages WHERE receiver=%s ORDER BY date DESC", (user,))
    msgs = cu.fetchall()
else:
    msgs = []

if msgs:
    st.markdown(f"#### You have {len(msgs)} message(s):")
    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)

    for idx, (s, m, d) in enumerate(msgs):
        date_str = d.strftime("%b %d, %Y at %I:%M %p") if hasattr(d, "strftime") else str(d)
        st.markdown(
            f"""
            <div class="modern-card" style="padding: 1.2rem;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                    <div style="display: flex; align-items: center; gap: 10px;">
                        <div style="width: 36px; height: 36px; background: #FFE4E6; color: #E11D48; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700;">
                            {s[0].upper()}
                        </div>
                        <div>
                            <span style="font-weight: 700; color: #0F172A; font-size: 1.05rem;">{s}</span>
                        </div>
                    </div>
                    <span style="font-size: 0.78rem; color: #94A3B8;">{date_str}</span>
                </div>
                <div style="background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 12px 14px; color: #334155; font-size: 0.95rem; line-height: 1.5; margin-bottom: 12px;">
                    {m}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button(f"💬 Reply to {s}", key=f"reply_{s}_{idx}"):
            st.session_state.chat_user = s
            st.switch_page("pages/5_Chat.py")
else:
    st.markdown(
        """
        <div class="modern-card" style="text-align: center; padding: 3rem 1rem;">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">📭</div>
            <h3 style="color: #0F172A; margin-bottom: 0.5rem;">Your Inbox is Empty</h3>
            <p style="color: #64748B;">When other users or requesters message you, their messages will appear here.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

