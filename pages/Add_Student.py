import streamlit as st
from database import get_connection

st.title("➕ Add Student")

# ================= INPUT FIELDS ================= #

name = st.text_input("Student Name")

email = st.text_input("Email")

phone = st.text_input("Phone Number")

department = st.text_input("Department")

year = st.selectbox(
    "Year",
    ["1st Year", "2nd Year", "3rd Year", "4th Year"]
)

password = st.text_input(
    "Password",
    type="password"
)

# ================= ADD STUDENT ================= #

if st.button("Add Student"):

    if (
        name == "" or
        email == "" or
        phone == "" or
        department == "" or
        password == ""
    ):

        st.warning("Please Fill All Fields")

    else:

        con = get_connection()
        cur = con.cursor()

        cur.execute("""
        INSERT INTO students(
            name,
            email,
            phone,
            department,
            year,
            password
        )
        VALUES(?,?,?,?,?,?)
        """, (
            name,
            email,
            phone,
            department,
            year,
            password
        ))

        con.commit()
        con.close()

        st.success("Student Added Successfully ✅")