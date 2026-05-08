import streamlit as st
from db import queries_db

def doctor_dashboard():
    st.title("👨‍⚕️ Doctor Dashboard")

    menu = st.radio(
        "Menu",
        ["View Queries", "Logout"],
        horizontal=True
    )

    if menu == "Logout":
        st.session_state.clear()
        st.session_state.page = "login"
        return

    # -------- VIEW QUERIES --------
    if len(queries_db) == 0:
        st.info("No patient queries yet")
        return

    for i, q in enumerate(queries_db):
        st.write(f"👤 {q['user']}")
        st.write(f"❓ {q['query']}")
        st.write(f"📌 {q['status']}")

        if q["status"] == "Pending":
            response = st.text_area("Response", key=i)

            if st.button("Submit", key=f"btn{i}"):
                queries_db[i]["response"] = response
                queries_db[i]["status"] = "Answered"
                st.success("Sent")

        else:
            st.success(q["response"])

        st.write("---")