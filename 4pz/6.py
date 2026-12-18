import sqlite3
from contextlib import closing
from pathlib import Path


def prepare_db(db_path):
    Path(db_path).unlink(missing_ok=True)
    con = sqlite3.connect(db_path, autocommit=False)
    try:
        con.execute(
            "CREATE TABLE tickets ("
            "seat TEXT PRIMARY KEY, "
            "name TEXT NOT NULL"
            ")"
        )
        con.execute(
            "INSERT INTO tickets VALUES (?, ?)",
            ("A1", "Капитан"),
        )
        con.commit()
    finally:
        con.close()


def book_trip(db_path, bookings):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        with con:
            for seat, name in bookings:
                con.execute(
                    "INSERT INTO tickets VALUES (?, ?)",
                    (seat, name),
                )


def read_tickets(db_path):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        rows = con.execute(
            "SELECT seat, name FROM tickets ORDER BY seat"
        ).fetchall()
    return rows


def demo():
    prepare_db("ship.db")

    book_trip(
        "ship.db",
        [("A2", "Кот"), ("A3", "Робот")],
    )
    print(read_tickets("ship.db"))

    prepare_db("ship.db")

    try:
        book_trip(
            "ship.db",
            [("A2", "Кот"), ("A1", "Пират")],
        )
    except sqlite3.IntegrityError:
        print("IntegrityError")

    print(read_tickets("ship.db"))


if __name__ == "__main__":
    demo()