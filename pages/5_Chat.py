import streamlit as st
import datetime
from db_init import get_connection
from sidebar import show_sidebar

show_sidebar()

if "username" not in st.session_state or not st.session_state.username:
    st.markdown(
        """
        <div class="modern-card" style="border-left: 4px solid #E11D48; text-align: center; padding: 2rem;">
            <div style="font-size: 2rem;">🔐</div>
            <h3 style="margin: 0.5rem 0; color: #0F172A;">Authentication Required</h3>
            <p style="color: #64748B;">Please log in to chat with blood donors or requesters.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("👉 Go to Login", type="primary", use_container_width=True):
        st.switch_page("pages/6_Login.py")
    st.stop()

current_user = st.session_state.username

st.markdown(
    """
    <div style="margin-bottom: 1.5rem;">
        <div class="badge-pill" style="background: #F3E8FF; color: #7E22CE; border: 1px solid #E9D5FF;">
            💬 SECURE MESSAGING
        </div>
        <h1 style="margin: 0; font-size: 2.2rem; font-weight: 800; color: #0F172A;">Donor Direct Chat</h1>
        <p style="color: #64748B; font-size: 1rem; margin-top: 4px;">
            Coordinate donation times, blood bank locations, and emergency details directly.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

try:
    con, cu = get_connection()
except Exception as e:
    st.error(f"⚠️ Database connection issue: {e}")
    con, cu = None, None

if cu:
    cu.execute("SELECT DISTINCT username FROM users WHERE username != %s", (current_user,))
    users = [u[0] for u in cu.fetchall()]
else:
    users = []

# Pre-select contact if opened from Request page
preselected_index = 0
if "chat_user" in st.session_state and st.session_state.chat_user in users:
    preselected_index = users.index(st.session_state.chat_user) + 1

contact = st.selectbox(
    "Select contact to chat with:",
    options=["-- Select a user --"] + users,
    index=preselected_index,
)

if contact and contact != "-- Select a user --":
    st.session_state.chat_user = contact

    header_col1, header_col2 = st.columns([4, 1], vertical_alignment="center")
    with header_col1:
        st.markdown(
            f"""
            <div style="display: flex; align-items: center; gap: 12px; margin: 10px 0 15px 0;">
                <div style="width: 44px; height: 44px; background: #FFE4E6; color: #E11D48; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 1.2rem;">
                    {contact[0].upper()}
                </div>
                <div>
                    <div style="font-size: 1.2rem; font-weight: 800; color: #0F172A;">{contact}</div>
                    <div style="font-size: 0.8rem; color: #16A34A; font-weight: 600;">● Active on BloodLink</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with header_col2:
        if st.button("🔄 Refresh", use_container_width=True):
            st.rerun()

    cu.execute(
        """
        SELECT sender, receiver, message, date
        FROM messages
        WHERE (sender = %s AND receiver = %s)
           OR (sender = %s AND receiver = %s)
        ORDER BY date ASC
        """,
        (current_user, contact, contact, current_user),
    )
    chats = cu.fetchall()

    chat_css = """
    <style>
    .chat-window {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 16px;
        padding: 1.25rem;
        max-height: 420px;
        overflow-y: auto;
        display: flex;
        flex-direction: column;
        gap: 12px;
        margin-bottom: 1.25rem;
    }
    .msg-wrap {
        display: flex;
        flex-direction: column;
        width: 100%;
    }
    .msg-bubble {
        padding: 10px 16px;
        border-radius: 18px;
        max-width: 72%;
        word-wrap: break-word;
        font-size: 0.95rem;
        line-height: 1.45;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    .msg-out {
        align-self: flex-end;
        background: linear-gradient(135deg, #E11D48 0%, #BE123C 100%);
        color: #FFFFFF !important;
        border-bottom-right-radius: 4px;
    }
    .msg-in {
        align-self: flex-start;
        background: #FFFFFF;
        color: #0F172A !important;
        border: 1px solid #E2E8F0;
        border-bottom-left-radius: 4px;
    }
    .msg-time {
        font-size: 0.72rem;
        margin-top: 4px;
        opacity: 0.7;
    }
    .time-out {
        align-self: flex-end;
        color: #94A3B8;
    }
    .time-in {
        align-self: flex-start;
        color: #94A3B8;
    }
    </style>
    """
    st.markdown(chat_css, unsafe_allow_html=True)

    chat_html = '<div class="chat-window">'
    if not chats:
        chat_html += """
        <div style="text-align: center; color: #94A3B8; padding: 2rem 0;">
            <div style="font-size: 2rem; margin-bottom: 6px;">💬</div>
            No messages yet. Send a greeting to start coordinating!
        </div>
        """
    else:
        for sender, receiver, message, date in chats:
            is_me = sender == current_user
            bubble_class = "msg-out" if is_me else "msg-in"
            time_class = "time-out" if is_me else "time-in"
            time_str = date.strftime("%b %d, %H:%M") if hasattr(date, "strftime") else str(date)
            chat_html += f"""
            <div class="msg-wrap">
                <div class="msg-bubble {bubble_class}">{message}</div>
                <div class="msg-time {time_class}">{time_str}</div>
            </div>
            """
    chat_html += "</div>"
    st.markdown(chat_html, unsafe_allow_html=True)

    with st.form("send_form", clear_on_submit=True):
        input_col, send_col = st.columns([5, 1], vertical_alignment="center")
        with input_col:
            new_msg = st.text_input("Type your message...", placeholder="e.g. Hello, I am at City Hospital...", label_visibility="collapsed")
        with send_col:
            submitted = st.form_submit_button("Send 🚀", type="primary", use_container_width=True)

        if submitted:
            if new_msg and new_msg.strip():
                now = datetime.datetime.now()
                cu.execute(
                    "INSERT INTO messages (sender, receiver, message, date) VALUES (%s,%s,%s,%s)",
                    (current_user, contact, new_msg.strip(), now),
                )
                con.commit()
                st.rerun()
            else:
                st.warning("⚠️ Cannot send an empty message.")
else:
    st.markdown(
        """
        <div class="modern-card" style="text-align: center; padding: 3rem 1rem;">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">💌</div>
            <h3 style="color: #0F172A; margin-bottom: 0.5rem;">No Chat Selected</h3>
            <p style="color: #64748B;">Select a user from the dropdown above or click "Chat" on any donor profile.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

