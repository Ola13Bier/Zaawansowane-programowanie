import sqlite3

connection = sqlite3.connect("movies.db")

cursor = connection.cursor()

cursor.execute("PRAGMA table_info(rankings)")

for column in cursor.fetchall():
    print(column)

connection.close()
