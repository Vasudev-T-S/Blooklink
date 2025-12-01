import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar

show_sidebar()
st.title("💬 Messages")

con, cu = get_connection()
user = st.session_state.get("username")

if not user:
    st.warning("Please login to view messages.")
    st.stop()

cu.execute("SELECT sender, message, date FROM messages WHERE receiver=%s ORDER BY date DESC", (user,))
msgs = cu.fetchall()

if msgs:
    for s, m, d in msgs:
        st.write(f"📩 From **{s}** at {d}:")
        st.info(m)
else:
    st.write("No messages yet.")
