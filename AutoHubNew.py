import streamlit as st
import random
import string

st.set_page_config(
    page_title="Auto Hub",
)

def generate_booking_id():
    return "AH-" + ''.join(
        random.choices(
            string.ascii_uppercase + string.digits,
            k=8
        )
    )

if "bookings" not in st.session_state:
    st.session_state.bookings = {}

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
        "Toyota Land Cruiser",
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

    booking_id = generate_booking_id()

    st.session_state.bookings[booking_id] = {
        "name": name,
        "phone": phone,
        "email": email,
        "car": car,
        "date": str(date),
        "slot": slot
    }

    st.success("✅ Test Drive Booked Successfully!")

    st.write("### Booking Details")

    st.write(f"👤 Name: {name}")
    st.write(f"📞 Phone: {phone}")
    st.write(f"📧 Email: {email}")
    st.write(f"🚗 Vehicle: {car}")
    st.write(f"📅 Date: {date}")
    st.write(f"⏰ Time: {slot}")

    st.write("### 🔑 Your Booking ID")

    st.code(booking_id)

    st.warning(
        "Please save this Booking ID. You can use it later to check your booking."
    )

st.markdown("---")

st.header("🔍 Check Your Booking")

search_id = st.text_input("Enter Booking ID")

if st.button("Find Booking"):

    if search_id in st.session_state.bookings:

        booking = st.session_state.bookings[search_id]

        st.success("✅ Booking Found!")

        st.write(f"👤 Name: {booking['name']}")
        st.write(f"📞 Phone: {booking['phone']}")
        st.write(f"📧 Email: {booking['email']}")
        st.write(f"🚗 Vehicle: {booking['car']}")
        st.write(f"📅 Date: {booking['date']}")
        st.write(f"⏰ Time: {booking['slot']}")

    else:
        st.error("❌ Booking ID Not Found")

st.markdown("---")

st.markdown("### 📞 Contact Us")
st.markdown("**Phone:** +91 956XXXXX05")

st.markdown("### 🌐 Website")
st.markdown(
    "[Auto Hub Website](https://gamma.app/docs/From-electric-vehicles-to-rugged-SUVs-luxury-sedans-to-high-perfo-l8gycapahc8xcq5)"
)

st.markdown("---")
st.caption("Auto Hub | Drive Your Dream Today")