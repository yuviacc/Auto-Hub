import streamlit as st

st.set_page_config(page_title="Auto Hub", page_icon="🚗")

st.image("logo.png", width=300)

st.header("Welcome To Auto Hub")
st.subheader("Book Your Test Drive Today")

st.markdown("---")

name = st.text_input("Full Name")

phone = st.text_input("Phone Number")

email = st.text_input("Email Address")

car = st.selectbox(
    "Select Vehicle",
    [
        "Toyota Hilux",
        "Toyota Fortuner",
        "BMW 5 Series",
        "Mercedes S-Class",
        "Mahindra Scorpio N",
        "Toyota Land Crusier",
        "BYD eMAX 7",
        "Thar Roxx Star Edition",
        "Porsche Cayenne",
        "Porsche 911 Carrera 4 GTS"
    ]
)

date = st.date_input("Preferred Date")

slot = st.selectbox(
    "Preferred Time Slot",
    [
        "09:00 AM",
        "10:00 AM",
        "11:00 AM",
        "12:00 PM",
        "02:00 PM",
        "03:00 PM",
        "04:00 PM",
        "05:00 PM"
    ]
)

if st.button("Book Test Drive"):
    st.success("✅ Test Drive Booked Successfully!")

    st.write("### Booking Details")
    st.write(f"👤 Name: {name}")
    st.write(f"📞 Phone: {phone}")
    st.write(f"📧 Email: {email}")
    st.write(f"🚗 Vehicle: {car}")
    st.write(f"📅 Date: {date}")
    st.write(f"⏰ Time: {slot}")


st.markdown("---")

st.markdown("### 📞 Contact Us")
st.markdown("**Phone:** +91 956XXXXX05")

st.markdown("### 🌐 Website")
st.markdown("[Auto Hub Website](https://gamma.app/docs/From-electric-vehicles-to-rugged-SUVs-luxury-sedans-to-high-perfo-l8gycapahc8xcq5)")

st.markdown("---")
st.caption("Auto Hub | Drive Your Dream Today")