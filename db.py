import random
import sqlite3
from pathlib import Path
import bcrypt

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "team_matching.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def split_csv_values(text):
    if not text:
        return []

    values = [
        value.strip()
        for value in text.split(",")
        if value.strip()
    ]

    unique_values = {}
    for value in values:
        key = value.casefold()
        if key not in unique_values:
            unique_values[key] = value

    return sorted(
        unique_values.values(),
        key=lambda value: value.casefold(),
    )

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            anonymous_number INTEGER UNIQUE NOT NULL,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            pin_hash TEXT NOT NULL,
            major_name TEXT NOT NULL,
            job_title TEXT,
            career_keywords TEXT,
            python_level TEXT NOT NULL,
            ml_level TEXT NOT NULL,
            domain_1 TEXT NOT NULL,
            domain_2 TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS preferences (
            student_id INTEGER PRIMARY KEY,
            preferred_student_id INTEGER,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(id),
            FOREIGN KEY (preferred_student_id) REFERENCES students(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teacher_evaluations (
            student_id INTEGER PRIMARY KEY,
            python_teacher TEXT,
            ml_teacher TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    """)

    conn.commit()
    conn.close()

def hash_pin(pin):
    return bcrypt.hashpw(
        pin.encode("utf-8"),
        bcrypt.gensalt(),
    ).decode("utf-8")

def verify_pin(pin, pin_hash):
    return bcrypt.checkpw(
        pin.encode("utf-8"),
        pin_hash.encode("utf-8"),
    )

def generate_anonymous_number():
    conn = get_connection()
    cursor = conn.cursor()

    while True:
        number = random.randint(1000, 9999)
        cursor.execute(
            "SELECT id FROM students WHERE anonymous_number = ?",
            (number,),
        )

        if cursor.fetchone() is None:
            conn.close()
            return number

def email_exists(email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id FROM students WHERE email = ?",
        (email,),
    )
    result = cursor.fetchone()
    conn.close()
    return result is not None

def save_student(
    name,
    email,
    pin,
    major_name,
    job_title,
    career_keywords,
    python_level,
    ml_level,
    domain_1,
    domain_2,
):
    anonymous_number = generate_anonymous_number()
    pin_hash = hash_pin(pin)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (
            anonymous_number,
            name,
            email,
            pin_hash,
            major_name,
            job_title,
            career_keywords,
            python_level,
            ml_level,
            domain_1,
            domain_2
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        anonymous_number,
        name,
        email,
        pin_hash,
        major_name,
        job_title,
        career_keywords,
        python_level,
        ml_level,
        domain_1,
        domain_2,
    ))

    conn.commit()
    conn.close()
    return anonymous_number

def login_student(email, pin):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM students WHERE email = ?",
        (email,),
    )
    student = cursor.fetchone()
    conn.close()

    if student is None:
        return None

    if not verify_pin(pin, student["pin_hash"]):
        return None

    return dict(student)

def get_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,),
    )
    student = cursor.fetchone()
    conn.close()

    if student is None:
        return None

    return dict(student)

def get_student_by_anonymous_number(anonymous_number):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM students WHERE anonymous_number = ?",
        (anonymous_number,),
    )
    student = cursor.fetchone()
    conn.close()

    if student is None:
        return None

    return dict(student)

def get_student_count():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT COUNT(*) AS count FROM students"
    )
    count = cursor.fetchone()["count"]
    conn.close()
    return count

def get_public_students(exclude_student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            anonymous_number,
            major_name,
            job_title,
            career_keywords,
            python_level,
            ml_level,
            domain_1,
            domain_2
        FROM students
        WHERE id != ?
        ORDER BY anonymous_number
    """, (exclude_student_id,))

    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def update_student(
    student_id,
    name,
    major_name,
    job_title,
    career_keywords,
    python_level,
    ml_level,
    domain_1,
    domain_2,
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET
            name = ?,
            major_name = ?,
            job_title = ?,
            career_keywords = ?,
            python_level = ?,
            ml_level = ?,
            domain_1 = ?,
            domain_2 = ?
        WHERE id = ?
    """, (
        name,
        major_name,
        job_title,
        career_keywords,
        python_level,
        ml_level,
        domain_1,
        domain_2,
        student_id,
    ))

    conn.commit()
    conn.close()

def get_job_title_options():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT job_title
        FROM students
        WHERE job_title IS NOT NULL
          AND TRIM(job_title) != ''
    """)

    rows = cursor.fetchall()
    conn.close()

    values = []
    for row in rows:
        values.extend(
            split_csv_values(row["job_title"])
        )

    unique_values = {}
    for value in values:
        key = value.casefold()
        if key not in unique_values:
            unique_values[key] = value

    return sorted(
        unique_values.values(),
        key=lambda value: value.casefold(),
    )

def get_career_keyword_options():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT career_keywords
        FROM students
        WHERE career_keywords IS NOT NULL
          AND TRIM(career_keywords) != ''
    """)

    rows = cursor.fetchall()
    conn.close()

    values = []
    for row in rows:
        values.extend(
            split_csv_values(row["career_keywords"])
        )

    unique_values = {}
    for value in values:
        key = value.casefold()
        if key not in unique_values:
            unique_values[key] = value

    return sorted(
        unique_values.values(),
        key=lambda value: value.casefold(),
    )

def save_preference(student_id, preferred_student_id):
    if (
        preferred_student_id is not None
        and student_id == preferred_student_id
    ):
        raise ValueError(
            "자기 자신은 선택할 수 없습니다."
        )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO preferences (
            student_id,
            preferred_student_id
        )
        VALUES (?, ?)

        ON CONFLICT(student_id)
        DO UPDATE SET
            preferred_student_id = excluded.preferred_student_id,
            updated_at = CURRENT_TIMESTAMP
    """, (
        student_id,
        preferred_student_id,
    ))

    conn.commit()
    conn.close()

def get_preference(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT preferred_student_id
        FROM preferences
        WHERE student_id = ?
    """, (student_id,))

    row = cursor.fetchone()
    conn.close()

    if row is None:
        return {
            "submitted": False,
            "preferred_student_id": None,
        }

    return {
        "submitted": True,
        "preferred_student_id":
            row["preferred_student_id"],
    }

def get_all_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT *
        FROM students
        ORDER BY anonymous_number
    """)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_teacher_evaluation(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM teacher_evaluations
        WHERE student_id = ?
    """, (student_id,))

    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None

    return dict(row)

def save_teacher_evaluation(
    student_id,
    python_teacher,
    ml_teacher,
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO teacher_evaluations (
            student_id,
            python_teacher,
            ml_teacher
        )
        VALUES (?, ?, ?)

        ON CONFLICT(student_id)
        DO UPDATE SET
            python_teacher = excluded.python_teacher,
            ml_teacher = excluded.ml_teacher,
            updated_at = CURRENT_TIMESTAMP
    """, (
        student_id,
        python_teacher,
        ml_teacher,
    ))

    conn.commit()
    conn.close()

def get_preference_submission_count():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT COUNT(*) AS count
        FROM preferences
    """)
    count = cursor.fetchone()["count"]
    conn.close()
    return count

def get_preference_status_rows():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s.id,
            s.name,
            s.anonymous_number,

            CASE
                WHEN p.student_id IS NULL THEN 0
                ELSE 1
            END AS submitted,

            p.preferred_student_id,

            target.anonymous_number
                AS preferred_anonymous_number,

            (
                SELECT COUNT(*)
                FROM preferences received
                WHERE received.preferred_student_id = s.id
            ) AS received_count

        FROM students s

        LEFT JOIN preferences p
            ON p.student_id = s.id

        LEFT JOIN students target
            ON target.id = p.preferred_student_id

        ORDER BY s.anonymous_number
    """)

    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_mutual_pairs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s1.id AS student_1_id,
            s1.name AS student_1_name,
            s1.anonymous_number AS student_1_number,

            s2.id AS student_2_id,
            s2.name AS student_2_name,
            s2.anonymous_number AS student_2_number

        FROM preferences p1

        JOIN preferences p2
            ON p1.student_id = p2.preferred_student_id
           AND p1.preferred_student_id = p2.student_id

        JOIN students s1
            ON s1.id = p1.student_id

        JOIN students s2
            ON s2.id = p1.preferred_student_id

        WHERE p1.preferred_student_id IS NOT NULL
          AND p1.student_id < p1.preferred_student_id

        ORDER BY s1.anonymous_number
    """)

    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_mutual_pairs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s1.id AS student_1_id,
            s1.name AS student_1_name,
            s1.anonymous_number AS student_1_number,
            s2.id AS student_2_id,
            s2.name AS student_2_name,
            s2.anonymous_number AS student_2_number
        FROM preferences p1
        JOIN preferences p2
            ON p1.student_id = p2.preferred_student_id
           AND p1.preferred_student_id = p2.student_id
        JOIN students s1
            ON s1.id = p1.student_id
        JOIN students s2
            ON s2.id = p1.preferred_student_id
        WHERE p1.preferred_student_id IS NOT NULL
          AND p1.student_id < p1.preferred_student_id
        ORDER BY s1.anonymous_number
    """)

    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]

def get_all_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM students
        ORDER BY anonymous_number
    """)

    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]

def get_all_students_with_teacher_evaluation():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s.id,
            s.anonymous_number,
            s.name,
            s.email,
            s.major_name,
            s.job_title,
            s.career_keywords,
            s.python_level,
            s.ml_level,
            s.domain_1,
            s.domain_2,
            te.python_teacher,
            te.ml_teacher
        FROM students s
        LEFT JOIN teacher_evaluations te
            ON s.id = te.student_id
        ORDER BY s.anonymous_number
    """)

    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]