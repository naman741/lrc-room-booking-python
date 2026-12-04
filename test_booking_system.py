#!/usr/bin/env python3
import os
from data_handler import (
    generate_booking_id,
    is_valid_date,
    load_bookings,
    load_rooms,
    save_bookings,
)
from slot_analyzer import check_clash, find_alternative_rooms, get_summary


def run_tests():
    rooms = load_rooms()
    test_csv = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "_test_bookings.csv")
    if os.path.exists(test_csv):
        os.remove(test_csv)

    results = []

    # Test 1 (Normal): Save and reload booking from CSV
    bookings = [{
        "booking_id": "BK001",
        "room_id": "GD101",
        "student_id": "S26CSEU0155",
        "student_name": "Naman Nandan",
        "date": "2026-12-04",
        "slot": "09:00-10:00",
        "group_size": 3,
        "purpose": "GD prep",
    }]
    save_bookings(bookings, test_csv)
    loaded = load_bookings(test_csv)
    results.append(("T1: Normal CSV save & reload", len(loaded) == 1 and generate_booking_id(loaded) == "BK002"))

    # Test 2 (Conflict): Detect room clash and suggest best-fit alternative
    status, _ = check_clash(loaded, "GD101", "2026-12-04", "09:00-10:00", "S26CSEU0163")
    alts = find_alternative_rooms(rooms, loaded, "GD101", "2026-12-04", "09:00-10:00", 3)
    results.append(("T2: Clash check & best-fit suggestion", status == "ROOM_CLASH" and alts[0]["room_id"] == "PHD01"))

    # Test 3 (Boundary): Group size 4 fits GD101 (capacity 4), 5 exceeds capacity
    cap = rooms["GD101"]["capacity"]
    results.append(("T3: Capacity boundary (4 vs 5)", (4 <= cap) and not (5 <= cap)))

    # Test 4 (Invalid Input): Reject invalid calendar date
    results.append(("T4: Invalid date rejection", is_valid_date("2026-12-04") and not is_valid_date("2026-02-30")))

    # Test 5 (Summary): Calculate total bookings and peak slot
    summary = get_summary(loaded)
    results.append(("T5: Peak slot summary", summary["total_bookings"] == 1 and "09:00-10:00" in summary["peak_slot"]))

    if os.path.exists(test_csv):
        os.remove(test_csv)

    print("\n--- Test Results ---")
    passed_all = True
    for name, ok in results:
        print(f"{name:<38} : {'PASS' if ok else 'FAIL'}")
        if not ok:
            passed_all = False

    if not passed_all:
        raise AssertionError("Some tests failed.")


if __name__ == "__main__":
    run_tests()
