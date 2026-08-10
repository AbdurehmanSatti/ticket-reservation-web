import sqlite3

DB_NAME = "reservations.db"


def get_connection():
    """Opens a connection to the SQLite database file."""
    return sqlite3.connect(DB_NAME)


def init_db():
    """Creates the tables if they don't already exist. Safe to run every time the app starts."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS seats (
            seat_number INTEGER PRIMARY KEY,
            customer_name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS waiting_list (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cancellations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            seat_number INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def save_seat(seat_number, customer_name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO seats (seat_number, customer_name) VALUES (?, ?)",
        (seat_number, customer_name)
    )
    conn.commit()
    conn.close()


def remove_seat(seat_number):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM seats WHERE seat_number = ?", (seat_number,))
    conn.commit()
    conn.close()


def load_all_seats():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT seat_number, customer_name FROM seats")
    rows = cursor.fetchall()
    conn.close()
    return rows


def save_to_waiting_list(customer_name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO waiting_list (customer_name) VALUES (?)", (customer_name,))
    conn.commit()
    conn.close()


def remove_first_from_waiting_list():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, customer_name FROM waiting_list ORDER BY id LIMIT 1")
    row = cursor.fetchone()
    if row:
        cursor.execute("DELETE FROM waiting_list WHERE id = ?", (row[0],))
        conn.commit()
    conn.close()
    return row[1] if row else None


def load_waiting_list():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT customer_name FROM waiting_list ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    return [r[0] for r in rows]


def save_cancellation(seat_number):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO cancellations (seat_number) VALUES (?)", (seat_number,))
    conn.commit()
    conn.close()


def remove_last_cancellation():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, seat_number FROM cancellations ORDER BY id DESC LIMIT 1")
    row = cursor.fetchone()
    if row:
        cursor.execute("DELETE FROM cancellations WHERE id = ?", (row[0],))
        conn.commit()
    conn.close()
    return row[1] if row else None


def load_cancellations():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT seat_number FROM cancellations ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    return [r[0] for r in rows]

if __name__ == "__main__":
    init_db()

    save_seat(101, "Ahmed Khan")
    save_seat(102, "Sara Ali")
    print("Seats in DB:", load_all_seats())

    remove_seat(101)
    print("After removing 101:", load_all_seats())

    save_to_waiting_list("Bilal")
    print("Waiting list in DB:", load_waiting_list())