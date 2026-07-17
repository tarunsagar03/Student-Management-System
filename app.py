import streamlit as st
from database import create_tables, get_connection

# Page Configuration
st.set_page_config(
    page_title="Student Management System",
    layout="wide"
)

# Create Database Tables
create_tables()

# ================= SESSION STATE ================= #

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# ================= LOGIN PAGE ================= #

if not st.session_state["logged_in"]:

    st.title("🔐 Admin Login")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        con = get_connection()
        cur = con.cursor()

        cur.execute(
            "SELECT * FROM admin WHERE username=? AND password=?",
            (username, password)
        )

        admin = cur.fetchone()

        con.close()

        if admin:

            st.session_state["logged_in"] = True

            st.success("Login Successful")

            st.rerun()

        else:

            st.error("Invalid Username or Password")

    st.stop()

# ================= HOME PAGE ================= #

st.sidebar.success("Logged In Successfully")

st.title("📚 Student Management System")

st.subheader("Welcome Admin 👋")

st.write("Use the sidebar to navigate between pages.")

# ================= FEATURES ================= #

st.markdown("### Features Included")

st.write("✅ Add Student")
st.write("✅ View Students")
st.write("✅ Attendance Management")
st.write("✅ Marks Management")
st.write("✅ Student Dashboard")
st.write("✅ Student Login")

# ================= LOGOUT ================= #

if st.sidebar.button("Logout"):

    st.session_state["logged_in"] = False

    st.rerun()