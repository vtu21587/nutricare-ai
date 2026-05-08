import streamlit as st

# -------- HIDE SIDEBAR --------
st.set_page_config(initial_sidebar_state="collapsed")

st.markdown("""
    <style>
        [data-testid="stSidebar"] {display: none;}
    </style>
""", unsafe_allow_html=True)

from pages.login import login_page
from pages.signup import signup_page
from pages.home import home_page
from pages.fitness import fitness_page
from pages.disease import disease_page
from pages.doctor_dashboard import doctor_dashboard
from pages.admin import admin_panel

# ---------------- SESSION ----------------
if "page" not in st.session_state:
    st.session_state.page = "login"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- ROUTING ----------------
if st.session_state.page == "login":
    login_page()

elif st.session_state.page == "signup":
    signup_page()

elif st.session_state.page == "home":
    home_page()

elif st.session_state.page == "fitness":
    fitness_page()

elif st.session_state.page == "disease":
    disease_page()

elif st.session_state.page == "doctor":
    doctor_dashboard()

elif st.session_state.page == "admin":
    admin_panel()