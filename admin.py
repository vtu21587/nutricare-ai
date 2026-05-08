import streamlit as st
from database import cursor, conn
from db import withdraw_requests, doctor_wallet

def admin_panel():

    # ================= BACKGROUND IMAGE (ONLY ADDITION) =================
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://img.freepik.com/free-photo/healthy-composition-with-delicious-fruits-almonds_23-2147636471.jpg?semt=ais_hybrid&w=740&q=80");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.title("🛡️ Admin Dashboard")

    # ================= SIMPLE ADMIN LOGIN =================
    if "admin_auth" not in st.session_state:

        st.subheader("🔐 Admin Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            if username == "admin" and password == "admin":
                st.session_state.admin_auth = True
                st.success("Login Success")
                st.rerun()
            else:
                st.error("Invalid Admin Credentials")

        return

    # ================= MENU =================
    if "admin_page" not in st.session_state:
        st.session_state.admin_page = "requests"

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📩 Doctor Requests"):
            st.session_state.admin_page = "requests"

    with col2:
        if st.button("💰 Wallet & Money"):
            st.session_state.admin_page = "wallet"

    page = st.session_state.admin_page

    # ================= DOCTOR REQUESTS (TABLE VIEW) =================
    if page == "requests":

        cursor.execute("SELECT * FROM doctors")
        docs = cursor.fetchall()

        st.markdown("## 📋 Doctor Requests Table")

        table_data = []

        for doc in docs:

            table_data.append({
                "ID": doc[0],
                "Username": doc[1],
                "Status": "Approved" if doc[3] == 1 else "Pending"
            })

        st.table(table_data)

        # -------- ACTION SECTION --------
        for i, doc in enumerate(docs):

            doc_id = doc[0]
            username = doc[1]

            st.markdown(f"### 👨‍⚕️ {username}")

            approve = st.checkbox("Approve", key=f"a_{i}")
            reject = st.checkbox("Reject", key=f"r_{i}")

            if st.button("Submit", key=f"b_{i}"):

                if approve and not reject:
                    cursor.execute(
                        "UPDATE doctors SET verified=1 WHERE id=?",
                        (doc_id,)
                    )
                    conn.commit()
                    st.success("Approved")

                elif reject and not approve:
                    cursor.execute(
                        "UPDATE doctors SET verified=0 WHERE id=?",
                        (doc_id,)
                    )
                    conn.commit()
                    st.error("Rejected")

            st.write("---")

    # ================= WALLET =================
    elif page == "wallet":

        st.subheader("💰 Withdrawal Requests")

        st.table(withdraw_requests)   # ✅ TABLE FORMAT

        for i, req in enumerate(withdraw_requests):

            col1, col2 = st.columns(2)

            with col1:
                if st.button("Approve", key=f"ap_{i}"):

                    if req["status"] != "Approved":

                        req["status"] = "Approved"

                        doctor = req["doctor"]
                        amount = req["amount"]

                        if doctor in doctor_wallet:
                            doctor_wallet[doctor] += amount
                        else:
                            doctor_wallet[doctor] = amount

                        cursor.execute(
                            "INSERT INTO payouts (doctor, amount, status) VALUES (?, ?, ?)",
                            (doctor, amount, "Paid")
                        )
                        conn.commit()

                        st.success(f"₹{amount} credited to {doctor}")

                    else:
                        st.warning("Already Approved")

            with col2:
                if st.button("Reject", key=f"re_{i}"):

                    if req["status"] != "Rejected":
                        req["status"] = "Rejected"
                        st.error("Rejected")

    # ================= LOGOUT =================
    if st.button("⬅ Logout"):
        st.session_state.admin_auth = False
        st.session_state.page = "login"