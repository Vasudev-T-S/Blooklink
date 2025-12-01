import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar


show_sidebar()
st.title("🩸 Request Blood Donor")


if "username" not in st.session_state or not st.session_state.username:
    st.warning("Please login to search for donors.")
    st.stop()


con, cu = get_connection()


st.subheader("🔍 Search Donors by Blood Group")

blood_group = st.selectbox(
    "Select Blood Group",
    options=["", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
    index=0
)

if st.button("🔎 Search"):
    if not blood_group:
        st.warning("Please select a blood group to search.")
    else:
        cu.execute("SELECT name, age, blood, contact, hcondition FROM donors WHERE blood = %s", (blood_group,))
        donors = cu.fetchall()

        if not donors:
            st.error(f"No donors found with blood group {blood_group}.")
        else:
            st.success(f"Found {len(donors)} donor(s) with blood group {blood_group}.")
            st.markdown("---")


            for donor in donors:
                name, age, blood, contact, hcondition = donor
                with st.container():
                    st.markdown(f"### 🧍 {name} ({blood})")
                    st.write(f"🎂 Age: {age}")
                    st.write(f"📞 Contact: {contact}")
                    st.write(f"💊 Health Condition: {hcondition or 'Good'}")

                    
                    if st.button(f"💬 Chat with {name}", key=name):
                        st.session_state.chat_user = name
                        st.success(f"Opening chat with {name}...")
                        st.switch_page("pages/5_Chat.py")
