import sqlite3
from datetime import datetime, timedelta

DB_NAME = "hotel.db"

def connect():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS guests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        address TEXT,
        category TEXT,
        room INTEGER UNIQUE,
        days INTEGER,
        price_per_day REAL,
        discount_percent REAL,
        total REAL,
        paid REAL,
        pending REAL,
        payment_status TEXT,
        payment_method TEXT,
        checkin_date TEXT,
        checkout_date TEXT
    )
    """)

    conn.commit()
    conn.close()

create_table()


def add_guest(name, phone, address, category, room, days,
              price_per_day, discount_percent,
              total, paid, payment_method, checkin_date):

    conn = connect()
    cursor = conn.cursor()

    checkin = datetime.strptime(checkin_date, "%d-%m-%Y")
    checkout = checkin + timedelta(days=days)
    checkout_date = checkout.strftime("%d-%m-%Y")

    pending = total - paid

    if pending == 0:
        status = "Paid"
    elif paid == 0:
        status = "Not Paid"
    else:
        status = "Partial"

    cursor.execute("""
    INSERT INTO guests
    (name, phone, address, category, room, days,
     price_per_day, discount_percent,
     total, paid, pending, payment_status,
     payment_method, checkin_date, checkout_date)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (name, phone, address, category, room, days,
     price_per_day, discount_percent,
     total, paid, pending, status,
     payment_method, checkin_date, checkout_date))

    conn.commit()
    conn.close()


def get_all_guests():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT name, phone, room, category, days,
           price_per_day, discount_percent,
           total, paid, pending, payment_status,
           checkin_date, checkout_date
    FROM guests
    """)

    data = cursor.fetchall()
    conn.close()
    return data

def get_guest_by_room(room):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT name, phone, address, category, room, days,
           price_per_day, discount_percent,
           total, paid, pending, payment_status,
           payment_method, checkin_date, checkout_date
    FROM guests WHERE room = ?
    """, (room,))

    guest = cursor.fetchone()
    conn.close()
    return guest

def get_occupied_rooms():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT room FROM guests")
    rooms = cursor.fetchall()
    conn.close()
    return [r[0] for r in rooms]

def get_guest_by_room(room):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT name, phone, address, category, room, days,
           price_per_day, discount_percent,
           total, paid, pending, payment_status,
           payment_method, checkin_date, checkout_date
    FROM guests WHERE room = ?
    """, (room,))

    guest = cursor.fetchone()
    conn.close()
    return guest

def get_pending_amount(room_number):
    """
    Fetch the pending amount for a specific room from guests table.
    """
    conn = connect()  # use your existing connect() function
    cursor = conn.cursor()
    cursor.execute("SELECT pending FROM guests WHERE room=?", (room_number,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else 0

def checkout_guest(room_number):
    """
    Remove guest from database when checked out.
    Returns True if successful, False if room not found.
    """
    conn = connect()
    cursor = conn.cursor()

    # Check if guest exists
    cursor.execute("SELECT * FROM guests WHERE room=?", (room_number,))
    guest = cursor.fetchone()

    if not guest:
        conn.close()
        return False  # room not found

    # Delete guest (checkout)
    cursor.execute("DELETE FROM guests WHERE room=?", (room_number,))

    conn.commit()
    conn.close()
    return True

def clear_pending_payment(room_number):
    """
    Set pending amount to 0 for a guest and mark payment_status as 'Paid'.
    """
    conn = connect()
    cursor = conn.cursor()

    # Check if guest exists
    cursor.execute("SELECT pending FROM guests WHERE room=?", (room_number,))
    guest = cursor.fetchone()
    if not guest:
        conn.close()
        return False  # room not found

    # Update pending to 0 and payment_status to 'Paid'
    cursor.execute("""
        UPDATE guests
        SET pending = 0,
            payment_status = 'Paid'
        WHERE room = ?
    """, (room_number,))

    conn.commit()
    conn.close()
    return True