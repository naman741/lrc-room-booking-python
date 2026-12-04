#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
import webbrowser

from data_handler import (
    BOOKINGS_FILE,
    TIME_SLOTS,
    generate_booking_id,
    is_valid_date,
    load_bookings,
    load_rooms,
    save_bookings,
)
from slot_analyzer import (
    check_clash,
    find_alternative_rooms,
    find_free_slots_in_room,
    get_summary,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(BASE_DIR, "web")
PORT = 8000


class BookingHandler(BaseHTTPRequestHandler):
    """Handles static web files and simple JSON requests for the booking app."""

    def log_message(self, format, *args):
        pass

    def _send_json(self, code, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, filepath, content_type):
        if not os.path.exists(filepath):
            self.send_error(404, "File not found")
            return
        with open(filepath, "rb") as f:
            content = f.read()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self._send_file(os.path.join(WEB_DIR, "index.html"), "text/html; charset=utf-8")
        elif self.path == "/style.css":
            self._send_file(os.path.join(WEB_DIR, "style.css"), "text/css; charset=utf-8")
        elif self.path == "/script.js":
            self._send_file(os.path.join(WEB_DIR, "script.js"), "application/javascript; charset=utf-8")
        elif self.path == "/bennett-logo.png":
            self._send_file(os.path.join(WEB_DIR, "bennett-logo.png"), "image/png")
        elif self.path == "/api/data":
            rooms = load_rooms()
            bookings = load_bookings(BOOKINGS_FILE)
            self._send_json(200, {
                "rooms": rooms,
                "time_slots": list(TIME_SLOTS),
                "bookings": bookings,
                "summary": get_summary(bookings),
            })
        else:
            self.send_error(404, "Not found")

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
        except ValueError:
            self._send_json(400, {"status": "ERROR", "message": "Invalid input data."})
            return

        if self.path == "/api/book":
            self._handle_book(data)
        elif self.path == "/api/cancel":
            self._handle_cancel(data)
        else:
            self.send_error(404, "Not found")

    def _handle_book(self, data):
        rooms = load_rooms()
        bookings = load_bookings(BOOKINGS_FILE)

        room_id = str(data.get("room_id", "")).strip().upper()
        date = str(data.get("date", "")).strip()
        slot = str(data.get("slot", "")).strip()
        student_id = str(data.get("student_id", "")).strip().upper()
        student_name = str(data.get("student_name", "")).strip()
        purpose = str(data.get("purpose", "")).strip()

        try:
            group_size = int(data.get("group_size", 0))
        except (TypeError, ValueError):
            self._send_json(400, {"status": "ERROR", "message": "Group size must be a whole number."})
            return

        if room_id not in rooms or slot not in TIME_SLOTS or not is_valid_date(date):
            self._send_json(400, {"status": "ERROR", "message": "Please enter a valid room, date, and slot."})
            return
        if not student_id or not student_name or not purpose:
            self._send_json(400, {"status": "ERROR", "message": "Student ID, name, and purpose are required."})
            return
        if group_size < 1 or group_size > 100:
            self._send_json(400, {"status": "ERROR", "message": "Group size must be between 1 and 100."})
            return

        # 1. Check student double-booking or room clash
        status, conflict = check_clash(bookings, room_id, date, slot, student_id)
        if status == "STUDENT_CLASH":
            self._send_json(200, {
                "status": "STUDENT_CLASH",
                "message": f"{student_id} already has a booking in {conflict['room_id']} at {slot} on {date}.",
            })
            return

        # 2. Check room capacity
        if group_size > rooms[room_id]["capacity"]:
            alts = find_alternative_rooms(rooms, bookings, room_id, date, slot, group_size)
            self._send_json(200, {
                "status": "CAPACITY_ERROR",
                "message": f"{room_id} only fits {rooms[room_id]['capacity']} people (group size is {group_size}).",
                "alternatives": alts,
            })
            return

        # 3. Check room clash
        if status == "ROOM_CLASH":
            alts = find_alternative_rooms(rooms, bookings, room_id, date, slot, group_size)
            free_slots = find_free_slots_in_room(bookings, room_id, date)
            self._send_json(200, {
                "status": "ROOM_CLASH",
                "message": f"{room_id} is already booked on {date} ({slot}) by {conflict['student_name']}.",
                "alternatives": alts,
                "free_slots": free_slots,
                "requested_room": room_id,
            })
            return

        new_booking = {
            "booking_id": generate_booking_id(bookings),
            "room_id": room_id,
            "student_id": student_id,
            "student_name": student_name,
            "date": date,
            "slot": slot,
            "group_size": group_size,
            "purpose": purpose,
        }
        bookings.append(new_booking)
        save_bookings(bookings, BOOKINGS_FILE)

        self._send_json(200, {
            "status": "OK",
            "message": f"Booking {new_booking['booking_id']} confirmed for {room_id} ({date}, {slot}).",
        })

    def _handle_cancel(self, data):
        bookings = load_bookings(BOOKINGS_FILE)
        target_id = str(data.get("booking_id", "")).strip().upper()

        for i, b in enumerate(bookings):
            if b["booking_id"] == target_id:
                bookings.pop(i)
                save_bookings(bookings, BOOKINGS_FILE)
                self._send_json(200, {"status": "OK", "message": f"Booking {target_id} cancelled."})
                return

        self._send_json(404, {"status": "ERROR", "message": f"Booking {target_id} not found."})


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), BookingHandler)
    url = f"http://127.0.0.1:{PORT}"
    print(f"Campus Room Booking running at {url}")
    print("Press Ctrl+C to stop.")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
