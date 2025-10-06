import sqlite3
con=sqlite3.connect("warehouse")
cursor=con.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY,")