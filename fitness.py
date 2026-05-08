import streamlit as st
from utils import calculate_bmi, bmi_category, calculate_calories
from db import queries_db

def fitness_page():

    # ================= BACKGROUND IMAGE (ONLY ADDITION) =================
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://t4.ftcdn.net/jpg/06/32/83/97/360_F_632839766_qIQFixoppOyd8w2M17B1ApTFnDDC9rXK.jpg");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.title("🏋️ Fitness Diet")

    if st.button("⬅ Back"):
        st.session_state.page = "home"

    # -------- BUTTON MENU --------
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        if st.button("📊 Generate Plan"):
            st.session_state.fit_page = "plan"

    with col2:
        if st.button("📩 Ask Doctor"):
            st.session_state.fit_page = "ask"

    with col3:
        if st.button("📬 Doctor Response"):
            st.session_state.fit_page = "response"

    # -------- NEW: RATING / HEART --------
    with col4:
        if st.button("💖 Rate / Heart"):
            st.session_state.fit_page = "rating"

    with col5:
        if st.button("🚪 Logout"):
            st.session_state.clear()
            st.session_state.page = "login"
            return

    if "fit_page" not in st.session_state:
        st.session_state.fit_page = "plan"

    page = st.session_state.fit_page

    # -------- 1. GENERATE PLAN --------
    if page == "plan":
        age = st.number_input("Age", 10, 80)
        height = st.number_input("Height (cm)", 100, 220)
        weight = st.number_input("Weight (kg)", 30, 150)

        goal = st.selectbox("Goal", ["Weight Loss", "Muscle Gain", "Maintain"])
        activity = st.selectbox("Activity", ["Sedentary", "Light", "Moderate", "Active"])
        living = st.selectbox("Living Type", ["Hostel", "Home"])

        if st.button("Generate Plan"):
            bmi = calculate_bmi(weight, height)
            cal = calculate_calories(weight, height, age, activity, goal)

            st.subheader(f"📊 BMI: {bmi:.2f} ({bmi_category(bmi)})")
            st.subheader(f"🔥 Calories: {cal}")

            if living == "Hostel":
                st.info("💰 Budget Diet: Idli, Rice, Eggs, Groundnuts")
            else:
                st.success("🥗 Balanced Diet: Oats, Fruits, Chicken, Nuts")

    # -------- 2. ASK DOCTOR --------
    elif page == "ask":
        st.subheader("📩 Ask Doctor")

        query = st.text_input("Enter your query", key="fit_query")
        report = st.file_uploader("Upload Report (optional)", key="fit_report")

        if st.button("Send Query"):
            queries_db.append({
                "user": st.session_state.user,
                "query": query,
                "report": report,
                "response": None,
                "status": "Pending"
            })
            st.success("Query sent!")

    # -------- 3. DOCTOR RESPONSE --------
    elif page == "response":
        st.subheader("📬 Doctor Responses")

        for q in queries_db:
            if q.get("user") == st.session_state.user:
                st.write(f"❓ {q.get('query')}")
                st.write(f"📌 Status: {q.get('status')}")

                if q.get("response"):
                    st.success(f"👨‍⚕️ {q.get('response')}")

                st.write("---")

    # -------- 4. RATING / HEART SYSTEM --------
    elif page == "rating":
        st.subheader("💖 Give Heart / ⭐ Rate Your Doctor")

        doctor_name = st.text_input("Doctor Name")
        rating = st.slider("Rate Doctor ⭐", 1, 5, 3)
        hearts = st.number_input("Give Hearts ❤️", 0, 100, 1)

        if st.button("Submit Feedback"):
            queries_db.append({
                "user": st.session_state.user,
                "doctor": doctor_name,
                "rating": rating,
                "hearts": hearts,
                "type": "rating"
            })
            st.success("Thank you for your feedback 💖")