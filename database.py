import sqlite3

# -------- CONNECT DATABASE --------
conn = sqlite3.connect("nutrition.db", check_same_thread=False)
cursor = conn.cursor()

# -------- CREATE TABLES --------
cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT,
    verified INTEGER DEFAULT 0,
    message TEXT,
    certificate TEXT,
    id_proof TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS ratings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    doctor TEXT,
    rating INTEGER,
    hearts INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS payouts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doctor TEXT,
    amount INTEGER,
    status TEXT
)
""")

conn.commit()