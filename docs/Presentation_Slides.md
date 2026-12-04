# Presentation Slides: LRC Room & GD Slot Booking System

Course: Computational Thinking and Programming (2026CSAE100)  
Bennett University | Batch 5 / Section 3 | Academic Year 2026–27  

---

## Slide 1: Title & Team Details
- **Title:** LRC (Learning Resource Center) GD, PhD & Lab Room Booking System
- **Team Members:**
  - Naman Nandan — S26CSEU0155
  - Akshit Negi — S26CSEU0163
  - Montek Agrawal — S26CSEU0168
  - Ajist Vajpayee — S26CSEU0153
- **Batch / Section:** Batch 5 / Section 3

---

## Slide 2: Problem Statement & Intended Users
- **Problem:** Informal/paper LRC bookings for GD rooms, PhD rooms, and labs cause double-bookings and small groups occupying large rooms.
- **Intended Users:** Undergraduate students, PhD scholars, project teams, and LRC coordinators.
- **Goal:** Prevent clashes, suggest best-fit free rooms, and show peak hours.

---

## Slide 3: Project Objectives
1. Store rooms and bookings in CSV files (`rooms.csv`, `bookings.csv`).
2. Show a daily slot-wise availability grid across all rooms.
3. Block room clashes, student double-bookings, and capacity overflows.
4. Suggest best-fit alternative rooms (`capacity - group_size`).
5. Support searching/cancelling bookings and viewing peak-slot summary.

---

## Slide 4: Program Modules
- `data_handler.py` — CSV read/write, unique ID generator, date check
- `slot_analyzer.py` — Clash detection, best-fit suggestion, summary
- `app.py` — Local Python `http.server` handling web requests
- `web/` — Clean browser UI (`index.html`, `style.css`, `script.js`)
- `test_booking_system.py` — 5 automated test cases

---

## Slide 5: Python Concepts Used
- **`tuple` (`TIME_SLOTS`):** Fixed 1-hour slots
- **`dict` (`rooms`, booking records):** Fast lookup by `room_id`
- **`list` (`bookings`, `suggestions`):** Dynamic record storage
- **`set` (`booked_rooms`, `students`):** Fast conflict check and unique student count
- **File Handling & Exceptions:** `csv` module, `try/except ValueError` & `datetime.strptime`

---

## Slide 6: Computational Features
- **Clash Detection:** Blocks both `STUDENT_CLASH` and `ROOM_CLASH`.
- **Best-Fit Suggestion:** Filters free rooms with `capacity >= group_size` and sorts by `extra_seats = capacity - group_size`.
- **Peak Slot Summary:** Computes total bookings, unique students, and busiest hour.

---

## Slide 7: Testing Summary (5 / 5 Passed)
1. Normal CSV save & reload (`BK001` -> `BK002`) — PASS
2. Room clash detection & best-fit suggestion (`PHD01` first) — PASS
3. Capacity boundary (`4` vs `5` in 4-seat `GD101`) — PASS
4. Invalid date rejection (`2026-02-30`) — PASS
5. Peak slot summary calculation — PASS

---

## Slide 8: Conclusion & Future Scope
- Working, modular Python project built cleanly with standard libraries.
- **Future Scope:** Multi-hour consecutive bookings and student login.
- **Live Demo & Questions**
