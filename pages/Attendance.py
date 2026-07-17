import streamlit as st
import pandas as pd
from datetime import date
from database import get_connection

st.title("📅 Attendance Management")

# ================= DATABASE CONNECTION ================= #

con = get_connection()
cur = con.cursor()

# ================= CREATE TABLE IF NOT EXISTS ================= #

cur.execute("""
CREATE TABLE IF NOT EXISTS attendance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    date TEXT,
    status TEXT
)
""")

con.commit()

# ================= FETCH STUDENTS ================= #

cur.execute("SELECT name FROM students")

students = [row[0] for row in cur.fetchall()]

# ================= IF NO STUDENTS ================= #

if len(students) == 0:

    st.warning("No Students Added Yet")

else:

    # ================= FORM ================= #

    student_name = st.selectbox(
        "Select Student",
        students
    )

    attendance_date = st.date_input(
        "Select Date",
        date.today()
    )

    status = st.selectbox(
        "Status",
        ["Present", "Absent"]
    )

    # ================= SAVE ================= #

    if st.button("Mark Attendance"):

        cur.execute("""
        INSERT INTO attendance(
            student_name,
            date,
            status
        )
        VALUES(?,?,?)
        """, (
            student_name,
            str(attendance_date),
            status
        ))

        con.commit()

        st.success("Attendance Added Successfully ✅")

# ================= VIEW RECORDS ================= #

st.subheader("📋 Attendance Records")

query = """
SELECT * FROM attendance
ORDER BY id DESC
"""

df = pd.read_sql(query, con)

if not df.empty:

    st.dataframe(df)

else:

    st.info("No Attendance Records Found")

# ================= CLOSE CONNECTION ================= #

con.close()