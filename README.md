# 🩸 BloodLink - Community Blood Donation & Emergency Network

> A modern, real-time community platform connecting blood donors and emergency requesters. Built with Python and Streamlit.

---

## ✨ Features

- **⚡ Instant Donor Search**: Filter voluntary donors by exact blood type (A+, A-, B+, B-, AB+, AB-, O+, O-).
- **📍 Geolocation Mapping**: GPS-assisted location detection for nearest donor-to-hospital routing.
- **💬 Real-Time In-App Chat**: WhatsApp/iMessage-style floating chat bubbles to coordinate donation logistics directly and securely.
- **📬 Dedicated Inbox**: Review incoming messages, coordination requests, and chat histories.
- **🩸 Blood Compatibility Guide**: Built-in reference for Universal Donors (O-) and Universal Recipients (AB+).
- **🔐 User Authentication**: Secure login and voluntary donor registration.

---

## 🛠️ Tech Stack

- **Frontend / UI**: [Streamlit](https://streamlit.io/) with custom modern CSS styling and responsive card components
- **Navigation**: [streamlit-option-menu](https://github.com/victoryhb/streamlit-option-menu)
- **Geolocation**: [streamlit-geolocation](https://github.com/dj-pearce/streamlit-geolocation) & [pandas](https://pandas.pydata.org/)
- **Database**: MySQL via [mysql-connector-python](https://dev.mysql.com/doc/connector-python/en/)

---

## 🚀 Quickstart Guide

### 1. Clone the repository
`ash
git clone https://github.com/Vasudev-T-S/Bloodlink.git
cd Bloodlink
`

### 2. Install dependencies
`ash
pip install -r requirements.txt
`

### 3. Database Setup
Ensure MySQL is running on your machine. The database loodlink and all required tables (users, donors, messages) are created automatically on launch.

Optional environment variables:
- DB_HOST (default: localhost)
- DB_USER (default: 
oot)
- DB_PASSWORD (default: 
oot@123)

### 4. Run the application
`ash
streamlit run app.py
`
