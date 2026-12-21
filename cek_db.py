import sqlite3

conn = sqlite3.connect("findhouse.db")
print("Kolom:", conn.execute("PRAGMA table_info(users)").fetchall())
print("Isi:", conn.execute("SELECT * FROM users").fetchall())