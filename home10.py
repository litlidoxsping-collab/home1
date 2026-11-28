import sqlite3

con = sqlite3.connect("FruitBasket.db")
cur = con.cursor()

cur.execute("DROP TABLE IF EXISTS Fruits")
cur.execute("CREATE TABLE Fruits (ID INTEGER PRIMARY KEY, Name TEXT, Color TEXT)")
cur.executemany("INSERT INTO Fruits (Name, Color) VALUES (?, ?)", [
    ("Яблуко", "Червоне"),
    ("Банан", "Жовтий"),
    ("Апельсин", "Помаранчевий")
])

cur.execute("UPDATE Fruits SET Color = 'Зелене' WHERE Name = 'Яблуко'")

print("Жовті:", cur.execute("SELECT * FROM Fruits WHERE Color = 'Жовтий'").fetchall())
print("Усі:", cur.execute("SELECT * FROM Fruits").fetchall())

con.commit()
con.close()