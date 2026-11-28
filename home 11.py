import sqlite3


class DB:
    def __init__(self, name="notes.db"):
        self.con = sqlite3.connect(name)
        self.cur = self.con.cursor()
        self.cur.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, text TEXT)")
        self.con.commit()

    def add(self, title, text):
        self.cur.execute("INSERT INTO notes (title, text) VALUES (?, ?)", (title, text))
        self.con.commit()

    def all(self):
        return self.cur.execute("SELECT id, title, text FROM notes").fetchall()

    def search(self, word):
        w = f"%{word}%"
        return self.cur.execute("SELECT id, title, text FROM notes WHERE title LIKE ? OR text LIKE ?", (w, w)).fetchall()

    def clear(self):
        self.cur.execute("DELETE FROM notes")
        self.con.commit()

    def close(self):
        self.con.close()


class UI:
    def __init__(self, db):
        self.db = db

    def show(self, rows):
        if not rows:
            print("Немає записів.")
        for r in rows:
            print(f"{r[0]}. {r[1]} — {r[2]}")

    def start(self):
        while True:
            print("\n1-Додати  2-Усі  3-Пошук  4-Очистити  5-Вихід")
            cmd = input("> ").strip()
            if cmd == "1":
                self.db.add(input("Назва: "), input("Текст: "))
                print("Додано.")
            elif cmd == "2":
                self.show(self.db.all())
            elif cmd == "3":
                self.show(self.db.search(input("Слово: ")))
            elif cmd == "4":
                self.db.clear()
                print("Очищено.")
            elif cmd == "5":
                break


def run():
    db = DB()
    try:
        UI(db).start()
    finally:
        db.close()


if __name__ == "__main__":
    run()