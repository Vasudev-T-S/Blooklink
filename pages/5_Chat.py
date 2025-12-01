import streamlit as st
import datetime
from db_init import get_connection
from sidebar import show_sidebar


show_sidebar()


if "username" not in st.session_state or not st.session_state.username:
    st.warning("⚠️ Please log in first.")
    st.stop()

current_user = st.session_state.username


con, cu = get_connection()

st.title("💬 Messages")


cu.execute("SELECT DISTINCT username FROM users WHERE username != %s", (current_user,))
users = [u[0] for u in cu.fetchall()]

contact = st.selectbox("Select a user to chat with:", [""] + users)

if contact:
    st.subheader(f"Chat with 💌 {contact}")

    
    if st.button("🔄 Refresh Chat"):
        st.rerun()

    
    cu.execute("""
        SELECT sender, receiver, message, date
        FROM messages
        WHERE (sender = %s AND receiver = %s)
           OR (sender = %s AND receiver = %s)
        ORDER BY date ASC
    """, (current_user, contact, contact, current_user))
    chats = cu.fetchall()

    
    chat_box_style = """
    <style>
    .chat-container {
        background-color: #f7f7f7;
        padding: 15px;
        border-radius: 12px;
        max-height: 400px;
        overflow-y: auto;
        border: 1px solid #ddd;
    }
    .message {
        margin-bottom: 12px;
        padding: 10px 15px;
        border-radius: 20px;
        display: inline-block;
        max-width: 75%;
        word-wrap: break-word;
    }
    .sender {
        background-color: #ff4b4b;
        color: white;
        align-self: flex-end;
        float: right;
    }
    .receiver {
        background-color: #e0e0e0;
        color: black;
        align-self: flex-start;
        float: left;
    }
    .timestamp {
        font-size: 10px;
        color: gray;
        clear: both;
        text-align: center;
    }
    </style>
    """
    st.markdown(chat_box_style, unsafe_allow_html=True)

    chat_html = '<div class="chat-container">'
    for sender, receiver, message, date in chats:
        role_class = "sender" if sender == current_user else "receiver"
        chat_html += f'<div class="message {role_class}">{message}</div>'
        chat_html += f'<div class="timestamp">{date.strftime("%Y-%m-%d %H:%M")}</div>'
    chat_html += "</div>"
    st.markdown(chat_html, unsafe_allow_html=True)

    st.markdown("---")

    
    new_msg = st.text_input("Type your message:")
    if st.button("Send", use_container_width=True):
        if new_msg.strip():
            now = datetime.datetime.now()
            cu.execute(
                "INSERT INTO messages (sender, receiver, message, date) VALUES (%s,%s,%s,%s)",
                (current_user, contact, new_msg, now),
            )
            con.commit()
            st.success("✅ Message sent!")
            st.rerun()
        else:
            st.warning("⚠️ Cannot send an empty message.")

else:
    st.info("💡 Select a contact from the dropdown to start chatting.")
