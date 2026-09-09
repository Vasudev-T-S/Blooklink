import streamlit as st
from db_init import get_connection
from sidebar import show_sidebar
from streamlit_geolocation import streamlit_geolocation
import pandas as pd

show_sidebar()

st.markdown(
    """
    <div style="margin-bottom: 1.5rem;">
        <div class="badge-pill" style="background: #FFE4E6; color: #E11D48; border: 1px solid #FECDD3;">
            ❤️ BECOME A LIFESAVER
        </div>
        <h1 style="margin: 0; font-size: 2.2rem; font-weight: 800; color: #0F172A;">Donor Registration</h1>
        <p style="color: #64748B; font-size: 1rem; margin-top: 4px;">
            Join our network of voluntary blood donors. Every registration helps save a life in emergencies.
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

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("### 👤 Personal Details")
    name = st.text_input("Full Name", placeholder="e.g. John Doe")
    age = st.number_input("Age (Years)", min_value=18, max_value=65, value=25)
    blood = st.selectbox(
        "Blood Group",
        options=["", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
        index=0,
        help="Select your verified blood type"
    )

with col2:
    st.markdown("### 📱 Contact & Security")
    contact = st.text_input("Contact Number", placeholder="+91 9876543210")
    hcondition = st.text_input("Health Condition (if any)", placeholder="e.g. None / Mild Asthma")
    password = st.text_input("Create Password", type="password", placeholder="••••••••")

st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
st.markdown("### 📍 Location Verification")
st.caption("We use your approximate GPS coordinates so requesters nearby can reach you quickly.")

loc = streamlit_geolocation()  
lat, lon = None, None

if loc and loc.get("latitude") and loc.get("longitude"):
    lat, lon = loc["latitude"], loc["longitude"]
    st.success(f"✅ Location detected: Latitude {lat:.4f}, Longitude {lon:.4f}")
    
    df = pd.DataFrame([[lat, lon]], columns=["lat", "lon"])
    st.map(df, zoom=13)
else:
    st.info("🌍 Click the **Detect Location** button above to verify your location on the map.")

st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)

if st.button("🩸 Complete Donor Registration", type="primary", use_container_width=True):
    if not name or not blood or not contact or not password:
        st.warning("⚠️ Please fill in all required fields (Name, Blood Group, Contact, Password).")
    elif not lat or not lon:
        st.warning("⚠️ Please allow location access before registering.")
    elif cu is None:
        st.error("Cannot connect to the database. Please ensure MySQL is running.")
    else:
        try:
            cu.execute(
                """
                INSERT INTO donors (name, age, blood, contact, hcondition, latitude, longitude, password)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
                """,
                (name, age, blood, contact, hcondition, lat, lon, password),
            )
            cu.execute("INSERT IGNORE INTO users (username, password) VALUES (%s,%s)", (name, password))
            con.commit()
            st.success("🎉 You are now registered as an active donor! Thank you for your generosity.")
            st.balloons()
        except Exception as err:
            st.error(f"Error saving donor: {err}")

