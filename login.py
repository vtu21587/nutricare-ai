import streamlit as st
from database import cursor

def login_page():

    # ================= BACKGROUND IMAGE (UNCHANGED) =================
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://img.freepik.com/free-photo/brown-paper-surrounded-by-healthy-chopped-vegetables-fruits-ingredients-table_23-2148026918.jpg?semt=ais_hybrid&w=740&q=80");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.title("🔐 NutriCare AI-Login")

    role = st.selectbox("Login As", ["User", "Doctor"])

    user = st.text_input("Email / Phone")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        # -------- USER LOGIN --------
        if role == "User":
            cursor.execute(
                "SELECT * FROM users WHERE username=? AND password=?",
                (user, password)
            )
            data = cursor.fetchone()

            if data:
                st.session_state.user = user
                st.session_state.role = "user"
                st.session_state.page = "home"
            else:
                st.error("Invalid user")

        # -------- DOCTOR LOGIN --------
        else:
            cursor.execute(
                "SELECT * FROM doctors WHERE username=? AND password=?",
                (user, password)
            )
            doc = cursor.fetchone()

            if doc:
                if doc[3] == 1:
                    st.session_state.user = user
                    st.session_state.role = "doctor"
                    st.session_state.page = "doctor"
                else:
                    st.warning(doc[4])
            else:
                st.error("Invalid doctor")

    # ================= BUTTONS SIDE BY SIDE (ONLY CHANGE) =================
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("Signup"):
            st.session_state.page = "signup"

    with col2:
        if st.button("Admin Panel"):
            st.session_state.page = "admin"