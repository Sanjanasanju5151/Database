import sqlite3

con = sqlite3.connect('Company.db')

cur = con.cursor()

cur.execute("""
        CREATE TABLE IF NOT EXISTS hi(
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER
        )
""")

con.commit()

cur.execute("DELETE FROM hi")

employees=(('Sanjana', 21),('Dhivya',20),('Dharshini',20))

cur.executemany("""
        INSERT INTO hi(name, age) 
        VALUES (?, ?)
""", employees)

con.commit()

cur.execute("SELECT * FROM hi")

result =cur.fetchall()

for i in result:
    print(i)