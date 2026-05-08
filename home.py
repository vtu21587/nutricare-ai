import streamlit as st

def home_page():

    # ================= BACKGROUND IMAGE (ONLY ADDITION) =================
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://img.freepik.com/free-photo/breakfast-composition-with-copyspace_23-2148104801.jpg?semt=ais_hybrid&w=740&q=80");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }

        /* Card style for buttons */
        div.stButton > button {
            height: 70px;
            width: 100%;
            font-size: 18px;
            font-weight: bold;
            border-radius: 12px;
            background-color: rgba(255,255,255,0.85);
            transition: 0.3s;
        }

        div.stButton > button:hover {
            transform: scale(1.05);
            background-color: #f0f0f0;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.title("🏠 User Dashboard")
    st.markdown("### Welcome to your Smart Health System 🌿")

    # -------- DASHBOARD STATS (CREATIVE TOUCH) --------
    colA, colB, colC = st.columns(3)

    with colA:
        st.metric("💪 Fitness Mode", "Active")

    with colB:
        st.metric("🩺 Health Monitor", "Online")

    with colC:
        st.metric("❤️ Wellness Score", "Good")

    st.markdown("---")
    st.markdown("## 📌 Choose Your Module")

    # -------- MAIN MENU --------
    col1, col2, col3 = st.columns(3)

    # -------- FITNESS --------
    with col1:
        if st.button("🏋️ Fitness Diet"):
            st.session_state.page = "fitness"

    # -------- DISEASE --------
    with col2:
        if st.button("🩺 Disease Diet"):
            st.session_state.page = "disease"

    # -------- LOGOUT --------
    with col3:
        if st.button("🚪 Logout"):
            st.session_state.clear()
            st.session_state.page = "login"