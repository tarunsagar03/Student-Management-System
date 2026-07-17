import streamlit as st
import pandas as pd
from database import get_connection

st.title("📝 Student Marks Management")

# ================= DATABASE CONNECTION ================= #

con = get_connection()
cur = con.cursor()

# ================= CREATE TABLE IF NOT EXISTS ================= #

cur.execute("""
CREATE TABLE IF NOT EXISTS marks(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    subject TEXT,
    marks INTEGER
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

    subject = st.text_input("Subject Name")

    marks = st.number_input(
        "Enter Marks",
        min_value=0,
        max_value=100
    )

    # ================= SAVE MARKS ================= #

    if st.button("Add Marks"):

        if subject == "":

            st.warning("Please Enter Subject Name")

        else:

            cur.execute("""
            INSERT INTO marks(
                student_name,
                subject,
                marks
            )
            VALUES(?,?,?)
            """, (
                student_name,
                subject,
                marks
            ))

            con.commit()

            st.success("Marks Added Successfully ✅")

# ================= VIEW MARKS ================= #

st.subheader("📋 Marks Records")

query = """
SELECT * FROM marks
ORDER BY id DESC
"""

df = pd.read_sql(query, con)

if not df.empty:

    st.dataframe(df)

else:

    st.info("No Marks Records Found")

# ================= CLOSE CONNECTION ================= #

con.close()