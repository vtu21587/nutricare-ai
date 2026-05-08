import streamlit as st
from db import queries_db, withdraw_requests, doctor_wallet, doctor_heart_balance

def doctor_dashboard():

    # ================= BACKGROUND IMAGE (ONLY ADDITION) =================
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://img.freepik.com/free-photo/supermarket-banner-concept-with-ingredients_23-2149421185.jpg?semt=ais_hybrid&w=740&q=80");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.title("👨‍⚕️ Doctor Dashboard")

    # -------- SESSION MENU --------
    if "doc_page" not in st.session_state:
        st.session_state.doc_page = "queries"

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("📩 Queries"):
            st.session_state.doc_page = "queries"

    with col2:
        if st.button("💖 Ratings"):
            st.session_state.doc_page = "ratings"

    with col3:
        if st.button("💰 Wallet"):
            st.session_state.doc_page = "wallet"

    with col4:
        if st.button("🚪 Logout"):
            st.session_state.page = "login"
            return

    page = st.session_state.doc_page

    total_hearts = 0

    # ================== 1. QUERIES ==================
    if page == "queries":

        if len(queries_db) == 0:
            st.info("No patient queries yet")
            return

        for i, q in enumerate(queries_db):

            if q.get("type") != "rating":

                st.markdown("### 📩 Patient Query")

                st.write(f"👤 User: {q.get('user')}")
                st.write(f"❓ Query: {q.get('query')}")
                st.write(f"📌 Status: {q.get('status')}")

                if q.get("report"):
                    st.write("📎 Medical report uploaded")

                if q.get("status") == "Pending":

                    response = st.text_area("Reply", key=f"r_{i}")

                    if st.button("Submit", key=f"s_{i}"):

                        queries_db[i]["response"] = response
                        queries_db[i]["status"] = "Answered"
                        st.success("Sent!")
                        st.rerun()

                else:
                    st.success(q.get("response"))

                st.write("---")

    # ================== 2. RATINGS ==================
    elif page == "ratings":

        st.markdown("### 💖 Patient Ratings & Hearts")

        for q in queries_db:
            if q.get("type") == "rating":

                st.write(f"👤 {q.get('user')}")
                st.write(f"⭐ {q.get('rating')}")
                st.write(f"❤️ {q.get('hearts')}")

                total_hearts += q.get("hearts", 0)

                st.write("---")

        st.success(f"Total Hearts: {total_hearts}")

    # ================== 3. WALLET ==================
    elif page == "wallet":

        st.markdown("### 💰 Doctor Wallet")

        for q in queries_db:
            if q.get("type") == "rating":
                total_hearts += q.get("hearts", 0)

        earnings = total_hearts * 1

        st.info(f"❤️ Hearts: {total_hearts}")
        st.success(f"💵 Wallet: ₹{earnings}")

        doctor = st.session_state.user

        remaining = doctor_heart_balance.get(doctor, total_hearts)

        st.subheader("❤️ Remaining Hearts")
        st.info(f"{remaining}")

        withdraw = st.number_input("Enter withdrawal amount", 0, earnings, 0)

        if st.button("Request Withdrawal 🏧"):

            if withdraw <= earnings:

                withdraw_requests.append({
                    "doctor": doctor,
                    "amount": withdraw,
                    "status": "Pending",
                    "hearts": total_hearts
                })

                doctor_heart_balance[doctor] = total_hearts - withdraw

                st.success("Request sent to admin 🛡️")

            else:
                st.error("Insufficient balance!")