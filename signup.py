import streamlit as st
import random
from database import cursor, conn

def signup_page():

    # ================= BACKGROUND IMAGE (ONLY ADDITION) =================
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://img.freepik.com/free-photo/traditional-salad-with-pieces-medium-rare-grilled-ahi-tuna-sesame-with-fresh-vegetable-salad-rice-plate_2829-18465.jpg?semt=ais_hybrid&w=740&q=80");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.title("📝 Signup")

    role = st.selectbox("Register As", ["User", "Doctor"])

    user = st.text_input("Email / Phone")
    password = st.text_input("Password", type="password")

    # ================= RANDOM OTP GENERATION =================
    if "otp" not in st.session_state:
        st.session_state.otp = str(random.randint(1000, 9999))

    # ---------------- USER SIGNUP ----------------
    if role == "User":
        if st.button("Create User"):
            if not user or not password:
                st.error("Please enter all fields")
            else:
                try:
                    cursor.execute(
                        "INSERT INTO users (username, password) VALUES (?, ?)",
                        (user, password)
                    )
                    conn.commit()
                    st.success("User account created successfully!")
                except:
                    st.warning("User already exists")

    # ---------------- DOCTOR SIGNUP ----------------
    else:
        cert = st.file_uploader("Upload Certificate")
        id_proof = st.file_uploader("Upload Aadhaar / ID Proof")

        st.info(f"🔐 Your OTP: {st.session_state.otp}")

        otp = st.text_input("Enter OTP")

        if st.button("Create Doctor"):

            if not user or not password:
                st.error("Please enter all fields")

            elif otp != st.session_state.otp:
                st.error("Invalid OTP")

            elif not cert or not id_proof:
                st.error("Please upload Certificate and ID Proof")

            else:
                try:
                    cursor.execute(
                        "INSERT INTO doctors (username, password, verified, message, certificate, id_proof) VALUES (?, ?, ?, ?, ?, ?)",
                        (user, password, 0, "⏳ Waiting for admin verification", cert.name, id_proof.name)
                    )
                    conn.commit()

                    st.success("Doctor account created! Waiting for admin approval.")

                    st.session_state.otp = str(random.randint(1000, 9999))

                except:
                    st.warning("Doctor already exists")

    if st.button("⬅ Back"):
        st.session_state.page = "login"