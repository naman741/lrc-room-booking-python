from data_handler import TIME_SLOTS


def check_clash(bookings, room_id, date, slot, student_id):
    """
    Check if the requested slot causes a student double-booking or room clash.
    Returns (status, conflicting_booking).
    """
    room_id = room_id.upper()
    student_id = student_id.upper()

    for b in bookings:
        if b["date"] == date and b["slot"] == slot and b["student_id"] == student_id:
            return "STUDENT_CLASH", b

    for b in bookings:
        if b["date"] == date and b["slot"] == slot and b["room_id"] == room_id:
            return "ROOM_CLASH", b

    return "OK", None


def _get_extra_seats(item):
    """Helper function for sorting rooms by smallest extra capacity."""
    return item["extra_seats"]


def find_alternative_rooms(rooms, bookings, requested_room_id, date, slot, group_size):
    """
    Find free rooms at the same date and slot that fit the group size,
    ordered from smallest fitting capacity to largest.
    """
    booked_rooms = set()
    for b in bookings:
        if b["date"] == date and b["slot"] == slot:
            booked_rooms.add(b["room_id"])

    suggestions = []
    for rid, info in rooms.items():
        if rid != requested_room_id and rid not in booked_rooms and info["capacity"] >= group_size:
            suggestions.append({
                "room_id": rid,
                "name": info["name"],
                "type": info["type"],
                "capacity": info["capacity"],
                "extra_seats": info["capacity"] - group_size,
            })

    suggestions.sort(key=_get_extra_seats)
    return suggestions


def find_free_slots_in_room(bookings, room_id, date):
    """Return a list of remaining free time slots for a room on a given date."""
    booked_slots = set()
    for b in bookings:
        if b["room_id"] == room_id and b["date"] == date:
            booked_slots.add(b["slot"])

    free_slots = []
    for slot in TIME_SLOTS:
        if slot not in booked_slots:
            free_slots.append(slot)
    return free_slots


def get_summary(bookings):
    """Return total bookings, unique student count, and peak time slot."""
    students = set()
    slot_counts = {}
    for slot in TIME_SLOTS:
        slot_counts[slot] = 0

    for b in bookings:
        students.add(b["student_id"])
        if b["slot"] in slot_counts:
            slot_counts[b["slot"]] += 1

    peak_slot = "None"
    peak_count = 0
    for slot, count in slot_counts.items():
        if count > peak_count:
            peak_count = count
            peak_slot = slot

    return {
        "total_bookings": len(bookings),
        "unique_students": len(students),
        "peak_slot": f"{peak_slot} ({peak_count})" if peak_count > 0 else "None",
    }
