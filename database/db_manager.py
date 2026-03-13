# import sqlite3
# import hashlib
# import os
# from datetime import datetime

# DB_PATH = "database/db.sqlite"


# def get_connection():
#     os.makedirs("database", exist_ok=True)
#     conn = sqlite3.connect(DB_PATH)
#     return conn


# def hash_password(password):
#     return hashlib.sha256(password.encode()).hexdigest()


# def create_tables():

#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS researchers(
#         id TEXT PRIMARY KEY,
#         password_hash TEXT,
#         created_at TEXT
#     )
#     """)

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS patients(
#         fetus_id TEXT PRIMARY KEY,
#         researcher_id TEXT,
#         father_name TEXT,
#         mother_name TEXT,
#         mother_age INTEGER,
#         pregnancy_week INTEGER,
#         sickle_cell_father INTEGER,
#         sickle_cell_mother INTEGER,
#         lactose_intolerance INTEGER,
#         vitamin_deficiency INTEGER,
#         known_snp_mutation INTEGER,
#         created_at TEXT
#     )
#     """)

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS predictions(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         fetus_id TEXT,
#         researcher_id TEXT,
#         sickle_cell_risk TEXT,
#         sickle_cell_pct REAL,
#         lactose_risk TEXT,
#         lactose_pct REAL,
#         vitamin_risk TEXT,
#         vitamin_pct REAL,
#         eye_color TEXT,
#         hair_color TEXT,
#         skin_pigmentation TEXT,
#         best_model TEXT,
#         snp_features TEXT,
#         created_at TEXT
#     )
#     """)

#     conn.commit()
#     conn.close()


# def seed_researchers():

#     conn = get_connection()
#     cursor = conn.cursor()

#     researchers = ["RES001", "RES002", "RES003"]

#     for r in researchers:

#         cursor.execute(
#             "INSERT OR IGNORE INTO researchers VALUES (?,?,?)",
#             (r, hash_password("genomics123"), datetime.now().isoformat())
#         )

#     conn.commit()
#     conn.close()


# def init_database():

#     create_tables()
#     seed_researchers()
#     print("Database initialized successfully.")


    


# if __name__ == "__main__":
#     init_database()


#     import sqlite3
# import hashlib
# import os
# from datetime import datetime

# DB_PATH = "database/db.sqlite"


# def get_connection():
#     os.makedirs("database", exist_ok=True)
#     conn = sqlite3.connect(DB_PATH)
#     return conn


# def hash_password(password):
#     return hashlib.sha256(password.encode()).hexdigest()


# def create_tables():

#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS researchers(
#         id TEXT PRIMARY KEY,
#         password_hash TEXT,
#         created_at TEXT
#     )
#     """)

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS patients(
#         fetus_id TEXT PRIMARY KEY,
#         researcher_id TEXT,
#         father_name TEXT,
#         mother_name TEXT,
#         mother_age INTEGER,
#         pregnancy_week INTEGER,
#         sickle_cell_father INTEGER,
#         sickle_cell_mother INTEGER,
#         lactose_intolerance INTEGER,
#         vitamin_deficiency INTEGER,
#         known_snp_mutation INTEGER,
#         created_at TEXT
#     )
#     """)

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS predictions(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         fetus_id TEXT,
#         researcher_id TEXT,
#         sickle_cell_risk TEXT,
#         sickle_cell_pct REAL,
#         lactose_risk TEXT,
#         lactose_pct REAL,
#         vitamin_risk TEXT,
#         vitamin_pct REAL,
#         eye_color TEXT,
#         hair_color TEXT,
#         skin_pigmentation TEXT,
#         best_model TEXT,
#         snp_features TEXT,
#         created_at TEXT
#     )
#     """)

#     conn.commit()
#     conn.close()


# def seed_researchers():

#     conn = get_connection()
#     cursor = conn.cursor()

#     researchers = ["RES001", "RES002", "RES003"]

#     for r in researchers:

#         cursor.execute(
#             "INSERT OR IGNORE INTO researchers VALUES (?,?,?)",
#             (r, hash_password("genomics123"), datetime.now().isoformat())
#         )

#     conn.commit()
#     conn.close()


# def init_database():

#     create_tables()
#     seed_researchers()
#     print("Database initialized successfully.")


#     def validate_login(user_id, password):

#     conn = get_connection()
#     cursor = conn.cursor()

#     hashed = hash_password(password)

#     cursor.execute(
#         "SELECT * FROM researchers WHERE id=? AND password_hash=?",
#         (user_id, hashed)
#     )

#     result = cursor.fetchone()

#     conn.close()

#     return result


# if __name__ == "__main__":
#     init_database()


import sqlite3
import hashlib
import os
from datetime import datetime

DB_PATH = "database/db.sqlite"


# ─────────────────────────────
# DATABASE CONNECTION
# ─────────────────────────────
def get_connection():
    os.makedirs("database", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    return conn


# ─────────────────────────────
# PASSWORD HASH
# ─────────────────────────────
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ─────────────────────────────
# CREATE TABLES
# ─────────────────────────────
def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS researchers(
        id TEXT PRIMARY KEY,
        password_hash TEXT,
        created_at TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        fetus_id TEXT PRIMARY KEY,
        researcher_id TEXT,
        father_name TEXT,
        mother_name TEXT,
        mother_age INTEGER,
        pregnancy_week INTEGER,
        sickle_cell_father INTEGER,
        sickle_cell_mother INTEGER,
        lactose_intolerance INTEGER,
        vitamin_deficiency INTEGER,
        known_snp_mutation INTEGER,
        created_at TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fetus_id TEXT,
        researcher_id TEXT,
        sickle_cell_risk TEXT,
        sickle_cell_pct REAL,
        lactose_risk TEXT,
        lactose_pct REAL,
        vitamin_risk TEXT,
        vitamin_pct REAL,
        eye_color TEXT,
        hair_color TEXT,
        skin_pigmentation TEXT,
        best_model TEXT,
        snp_features TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


# ─────────────────────────────
# SEED DEFAULT RESEARCHERS
# ─────────────────────────────
def seed_researchers():

    conn = get_connection()
    cursor = conn.cursor()

    researchers = ["RES001", "RES002", "RES003"]

    for r in researchers:
        cursor.execute(
            "INSERT OR IGNORE INTO researchers VALUES (?,?,?)",
            (r, hash_password("genomics123"), datetime.now().isoformat())
        )

    conn.commit()
    conn.close()


# ─────────────────────────────
# INITIALIZE DATABASE
# ─────────────────────────────
def init_database():

    create_tables()
    seed_researchers()
    print("Database initialized successfully.")


# ─────────────────────────────
# LOGIN VALIDATION
# ─────────────────────────────
def validate_login(user_id, password):

    conn = get_connection()
    cursor = conn.cursor()

    hashed = hash_password(password)

    cursor.execute(
        "SELECT * FROM researchers WHERE id=? AND password_hash=?",
        (user_id, hashed)
    )

    result = cursor.fetchone()

    conn.close()

    return result


# ─────────────────────────────
# RUN FILE DIRECTLY
# ─────────────────────────────
if __name__ == "__main__":
    init_database()