import csv
import os
from datetime import datetime

# Fixed 1-hour daily slots stored as a tuple
TIME_SLOTS = (
    "09:00-10:00",
    "10:00-11:00",
    "11:00-12:00",
    "12:00-13:00",
    "14:00-15:00",
    "15:00-16:00",
    "16:00-17:00",
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOMS_FILE = os.path.join(BASE_DIR, "data", "rooms.csv")
BOOKINGS_FILE = os.path.join(BASE_DIR, "data", "bookings.csv")

BOOKING_HEADERS = [
    "booking_id",
    "room_id",
    "student_id",
    "student_name",
    "date",
    "slot",
    "group_size",
    "purpose",
]


def load_rooms(filepath=ROOMS_FILE):
    """Load rooms from rooms.csv into a dictionary."""
    rooms = {}
    try:
        with open(filepath, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                room_id = row["room_id"].strip().upper()
                rooms[room_id] = {
                    "name": row["room_name"].strip(),
                    "type": row["room_type"].strip(),
                    "capacity": int(row["capacity"]),
                }
    except (FileNotFoundError, ValueError, KeyError) as err:
        print(f"Error loading rooms: {err}")
    return rooms


def load_bookings(filepath=BOOKINGS_FILE):
    """Load bookings from bookings.csv into a list of dictionaries."""
    bookings = []
    if not os.path.exists(filepath):
        return bookings

    try:
        with open(filepath, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                bookings.append({
                    "booking_id": row["booking_id"].strip().upper(),
                    "room_id": row["room_id"].strip().upper(),
                    "student_id": row["student_id"].strip().upper(),
                    "student_name": row["student_name"].strip(),
                    "date": row["date"].strip(),
                    "slot": row["slot"].strip(),
                    "group_size": int(row["group_size"]),
                    "purpose": row["purpose"].strip(),
                })
    except (ValueError, KeyError) as err:
        print(f"Error loading bookings: {err}")
    return bookings


def save_bookings(bookings, filepath=BOOKINGS_FILE):
    """Write all booking records back to bookings.csv."""
    try:
        with open(filepath, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=BOOKING_HEADERS)
            writer.writeheader()
            for item in bookings:
                writer.writerow(item)
        return True
    except OSError as err:
        print(f"Error saving bookings: {err}")
        return False


def generate_booking_id(bookings):
    """Return the next booking ID (e.g., BK011)."""
    highest = 0
    for b in bookings:
        bid = b["booking_id"]
        if bid.startswith("BK") and bid[2:].isdigit():
            num = int(bid[2:])
            if num > highest:
                highest = num
    return f"BK{highest + 1:03d}"


def is_valid_date(date_text):
    """Check if date_text is a valid YYYY-MM-DD calendar date."""
    if len(date_text) != 10:
        return False
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False
