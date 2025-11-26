import sqlite3
import os

DB_PATH = "data/users.db"
os.makedirs("data", exist_ok=True)

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

# Create table
c.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    address TEXT
)
''')

# Insert two demo users (IDs will be 1 and 2)
c.execute("DELETE FROM users")  # reset for reproducible builds
c.execute("INSERT OR REPLACE INTO users (id, username, password, email, phone, address) VALUES (1, 'alice', 'alice123', 'alice@example.com', '111-222-3333', '1 Wonderland Ave')")
c.execute("INSERT OR REPLACE INTO users (id, username, password, email, phone, address) VALUES (2, 'bob', 'bob123', 'bob@example.com', '444-555-6666', '2 Builder Rd')")

conn.commit()
conn.close()

print(f"Initialized DB at {DB_PATH}")
