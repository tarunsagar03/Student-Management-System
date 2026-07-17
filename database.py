import sqlite3


def get_connection():
    return sqlite3.connect("student.db", check_same_thread=False)


def create_tables():

    con = get_connection()
    cur = con.cursor()

    # ================= STUDENTS TABLE ================= #

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        department TEXT,
        year TEXT,
        password TEXT
    )
    """)

    # ================= ADMIN TABLE ================= #

    cur.execute("""
    CREATE TABLE IF NOT EXISTS admin(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )
    """)

    # ================= ATTENDANCE TABLE ================= #

    cur.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_name TEXT,
        date TEXT,
        status TEXT
    )
    """)

    # ================= MARKS TABLE ================= #

    cur.execute("""
    CREATE TABLE IF NOT EXISTS marks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_name TEXT,
        subject TEXT,
        marks INTEGER
    )
    """)

    # ================= DEFAULT ADMIN ================= #

    cur.execute(
        "SELECT * FROM admin WHERE username=?",
        ("admin",)
    )

    admin = cur.fetchone()

    if not admin:

        cur.execute("""
        INSERT INTO admin(username, password)
        VALUES(?, ?)
        """, ("admin", "admin123"))

    con.commit()
    con.close()


# Run Automatically
create_tables()
