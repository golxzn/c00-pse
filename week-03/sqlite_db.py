import sqlite3
from sqlite3 import (
	Connection as SQLiteConnection,
	Cursor     as SQLiteCursor
)

connection: SQLiteConnection = sqlite3.connect('example.db')
cursor    : SQLiteCursor     = connection.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS Users (
  id      INTEGER UNIQUE PRIMARY KEY,
  name    TEXT NOT NULL,
  address TEXT,
  email   TEXT NOT NULL UNIQUE,
  phone   TEXT
)
''')

users: list[tuple] = [
	("Mia Chen", "Albany, Auckland", "mia@example.com", "0211234567"),
	("Noah Patel", "Takapuna, Auckland", "noah@example.com", "0212345678"),
	("Ava Wilson", "Glenfield, Auckland", "ava@example.com", "0213456789"),
	("Leo Martin", "Browns Bay, Auckland", "leo@example.com", "0214567890"),
]

cursor.executemany("""
INSERT INTO Users (name, address, email, phone)
VALUES (?, ?, ?, ?)
ON CONFLICT(email) DO NOTHING
""", users)

cursor.execute('SELECT name, email, phone FROM Users ORDER BY id')

def print_records(title: str, records: list) -> None:
	print(title)
	for row in records:
		print(f'{row[0]:0>3}', end='')
		for element in row[1:]:
			print(f'{str(element):.>25}', end='')
		print()
	print()

print_records("Fetch all", cursor.fetchall())

cursor.execute('SELECT * FROM Users WHERE name="Noah Patel"')
print_records("Select Noah", cursor.fetchall())

for order in ["DESC", "ASC"]:
	cursor.execute(f'SELECT * FROM Users ORDER BY name {order}')
	print_records(order, cursor.fetchall())


cursor.execute('DELETE FROM Users WHERE name="Noah Patel"')


cursor.execute('UPDATE Users SET name="Alice Chen" WHERE name="Mia Chen"')

page_idx        : int = 0
records_per_page: int = 10
offset          : int = page_idx * records_per_page

def make_select_page_query(table: str, records_per_page: int, page_idx: int) -> str:
	offset: int = page_idx * records_per_page
	return f'SELECT * FROM {table} LIMIT {records_per_page} OFFSET {offset}'

cursor.execute(make_select_page_query('Users', 10, 0))
print_records('Page of Users', cursor.fetchall())


cursor.execute("""
CREATE TABLE IF NOT EXISTS Orders (
  id          INTEGER PRIMARY KEY,
  user_id     INTEGER NOT NULL REFERENCES Users(id),
  total_cents INTEGER NOT NULL
)
""")

cursor.executemany("""
INSERT INTO Orders (user_id, total_cents)
  SELECT id, 2450 FROM Users
  WHERE email = ?
""", ("mia@example.com"))

cursor.execute(make_select_page_query('Orders', 10, 0))
print_records('Page of Orders', cursor.fetchall())


connection.commit()
connection.close()
