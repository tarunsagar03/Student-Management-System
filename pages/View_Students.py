import streamlit as st
import pandas as pd
from database import get_connection

st.title("👨‍🎓 View Students")

# ================= DATABASE CONNECTION ================= #

con = get_connection()

# ================= FETCH STUDENTS ================= #

try:

    query = """
    SELECT * FROM students
    ORDER BY id DESC
    """

    df = pd.read_sql(query, con)

    # ================= DISPLAY ================= #

    if not df.empty:

        st.dataframe(df)

        st.success(f"Total Students: {len(df)}")

    else:

        st.warning("No Students Added Yet")

except:

    st.error("Students Table Does Not Exist")

# ================= CLOSE CONNECTION ================= #

con.close()