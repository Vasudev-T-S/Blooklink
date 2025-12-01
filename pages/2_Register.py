import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar
from streamlit_geolocation import streamlit_geolocation
import pandas as pd


show_sidebar()
st.title("🩸 Donor Registration")

con, cu = get_connection()


name = st.text_input("Full Name")
age = st.number_input("Age", min_value=18, max_value=65)
blood = st.selectbox(
    "Select Blood Group",
    options=["", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
    index=0
)
contact = st.text_input("Contact Number")
hcondition = st.text_input("Health Condition (if any)")
password = st.text_input("Password", type="password")


st.subheader("📍 Detect Your Location")

loc = streamlit_geolocation()  
lat, lon = None, None

if loc and loc.get("latitude") and loc.get("longitude"):
    lat, lon = loc["latitude"], loc["longitude"]
    st.success(f"✅ Location detected successfully!")

    
    df = pd.DataFrame([[lat, lon]], columns=["lat", "lon"])
    st.map(df, zoom=13)
else:
    st.info("🌍 Click the **Detect Location** button above to fetch your location on map.")


if st.button("Register"):
    if not name or not blood or not contact or not password:
        st.warning("⚠️ Please fill in all required fields.")
    elif not lat or not lon:
        st.warning("⚠️ Please allow location access before registering.")
    else:
        cu.execute(
            """
            INSERT INTO donors (name, age, blood, contact, hcondition, latitude, longitude, password)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (name, age, blood, contact, hcondition, lat, lon, password),
        )
        cu.execute("INSERT IGNORE INTO users (username, password) VALUES (%s,%s)", (name, password))
        con.commit()
        st.success("✅ Donor registered successfully!")
