# BENNETT UNIVERSITY
**School of Computer Science Engineering and Technology**  
**Computational Thinking and Programming (Course Code: 2026CSAE100)**  

## PYTHON PROJECT REPORT

### Project Title
**LRC (Learning Resource Center) GD, PhD & Lab Room Booking System**

| Field | Details |
| --- | --- |
| Student Name | Naman Nandan |
| Enrollment Number | S26CSEU0155 |
| Batch / Section | Batch 5 / Section 3 |
| Team Member 2 | Akshit Negi (S26CSEU0163) |
| Team Member 3 | Montek Agrawal (S26CSEU0168) |
| Team Member 4 | Ajist Vajpayee (S26CSEU0153) |

**Academic Year:** 2026–27

---

## Problem Statement

**What is the problem?**  
In the campus Learning Resource Center (LRC), students and researchers frequently book Group Discussion (GD) rooms, PhD rooms, and computer labs for group discussions, project work, and research reviews. When bookings are managed on paper registers or informal messages, double-bookings happen often and small 2–4 person groups end up taking large GD rooms or labs when smaller rooms are free.

**Who faces this problem?**  
Undergraduate students, project groups, and lab/library coordinators.

**Why is it useful to solve this problem?**  
A simple Python booking system avoids double-bookings automatically, suggests appropriately sized free rooms, and shows which slots are busiest.

---

## Project Objectives

1. Store campus room details and bookings in CSV files (`rooms.csv` and `bookings.csv`).
2. Display a daily slot-wise availability grid across all rooms.
3. Prevent room clashes, student double-bookings, and capacity overflows.
4. Suggest best-fit alternative rooms (`capacity - group_size`) when a room is unavailable.
5. Support searching/cancelling bookings and summarizing peak booking hours.

---

## Main Features / Modules

| S. No. | Module / Feature | Description |
| --- | --- | --- |
| 1 | `data_handler.py` | Loads/saves CSV files, generates unique booking IDs (`BK001`...), and validates `YYYY-MM-DD` dates. |
| 2 | `slot_analyzer.py` | Checks student and room clashes, finds best-fit free rooms, and computes peak-slot summary. |
| 3 | `app.py` | Runs a local Python `http.server` that serves the web page and handles booking/cancel requests. |
| 4 | `web/` (`index.html`, `style.css`, `script.js`) | Clean browser interface for viewing the grid, booking slots, and searching/cancelling records. |
| 5 | `test_booking_system.py` | Runs 5 test cases covering normal, clash, boundary, invalid date, and summary checks. |

---

## Algorithm / Flowchart / Program Design

### Algorithm / Pseudocode

1. **Start**
2. Start Python server (`app.py`) and load `rooms` from `data/rooms.csv` and `bookings` from `data/bookings.csv`.
3. Display daily availability grid by mapping `(room_id, slot)` to existing bookings.
4. When a user submits a booking (`room_id`, `date`, `slot`, `student_id`, `student_name`, `group_size`, `purpose`):
   - Validate inputs (valid room, valid date, positive group size).
   - Check if `student_id` already has a booking at `(date, slot)`; if yes, block double-booking.
   - Check if `group_size > capacity` or `(room_id, date, slot)` is occupied; if yes, find free rooms with `capacity >= group_size`, sort by `capacity - group_size`, and display suggestions.
   - Otherwise, generate a new `booking_id`, append to `bookings`, and save to `data/bookings.csv`.
5. When a user cancels a booking, remove it by `booking_id` and save `data/bookings.csv`.
6. Compute total bookings, unique students, and peak time slot for the summary bar.
7. **Stop**

### Program Design Diagram

```text
+-------------------------------------------------------+
|                web/ (Browser UI)                      |
|   Availability Grid | Book Form | All Bookings Table  |
+--------------------------+----------------------------+
                           | HTTP (GET / POST)
                           v
+-------------------------------------------------------+
|                      app.py                           |
|       (Built-in Python http.server Routes)            |
+------------+---------------------------+--------------+
             |                           |
             v                           v
+-------------------------+   +-------------------------+
|    data_handler.py      |   |    slot_analyzer.py     |
| - load_rooms/bookings   |   | - check_clash()         |
| - save_bookings         |   | - find_alternative_rooms|
| - is_valid_date         |   | - get_summary()         |
+------------+------------+   +-------------------------+
             |
             v
  data/rooms.csv & bookings.csv
```

---

## Python Concepts Used

| Python Concept | Where / How It Is Used |
| --- | --- |
| Variables and Data Types | Room IDs, names, dates (`str`), capacities and group sizes (`int`), validation results (`bool`). |
| Conditional Statements | Input validation, capacity checks, and clash checks (`STUDENT_CLASH`, `ROOM_CLASH`). |
| Loops | `for` loops to scan bookings, count slot totals, and find free rooms. |
| Lists / Tuples / Sets / Dictionaries | `tuple` for fixed `TIME_SLOTS`; `dict` for `rooms` and booking records; `list` for loaded `bookings` and suggestions; `set` for `booked_rooms` and unique `students`. |
| Functions | Modular functions across `data_handler.py`, `slot_analyzer.py`, and `app.py`. |
| File Handling | Reading and writing `rooms.csv` and `bookings.csv` using Python's `csv` module. |
| Exception Handling | `try/except ValueError` for integers and `datetime.strptime` dates; `FileNotFoundError`/`OSError` for CSV files. |
| Libraries Used, if any | Standard Python libraries only: `csv`, `os`, `datetime`, `json`, `http.server`, `webbrowser`. |

---

## Computational Feature

1. **Two-Level Clash Detection (`check_clash`)**: Checks whether the student already has another room booked at that `(date, slot)` (`STUDENT_CLASH`) and whether the requested room is already occupied (`ROOM_CLASH`).
2. **Best-Fit Room Recommendation (`find_alternative_rooms`)**: Uses a `set` of booked rooms at `(date, slot)` to find free rooms with `capacity >= group_size`, then sorts them by `extra_seats = capacity - group_size` so small groups are matched to smaller fitting rooms first.
3. **Peak Slot Summary (`get_summary`)**: Counts unique students with a `set` and finds the slot with the highest booking count.

---

## Important Outputs / Screenshots

*(Run `python3 app.py` and paste 3 screenshots of the browser window below.)*

### Screenshot 1: Daily Availability Grid & Book Slot Form
[Insert Screenshot 1 Here]

### Screenshot 2: Clash Detection & Best-Fit Room Suggestion
[Insert Screenshot 2 Here]

### Screenshot 3: All Bookings Search & Cancel Table
[Insert Screenshot 3 Here]

---

## Testing

All tests were executed via `python3 test_booking_system.py`.

| Test | Input | Expected Output | Actual Output | Result |
| --- | --- | --- | --- | --- |
| 1 (Normal) | Save booking `BK001` (`GD101`, `2026-12-04`, `09:00-10:00`) and reload CSV | 1 record loaded; next ID `BK002` | 1 record loaded; next ID `BK002` | Pass |
| 2 (Conflict) | Book `GD101` at occupied slot; check alternative for group of 3 | `ROOM_CLASH`; first suggestion `PHD01` | `ROOM_CLASH`; `PHD01` suggested first | Pass |
| 3 (Boundary) | Check group size `4` and `5` for `GD101` (capacity `4`) | `4` allowed; `5` rejected | `4 <= 4` True; `5 <= 4` False | Pass |
| 4 (Invalid Input) | Check dates `"2026-12-04"` and `"2026-02-30"` | Valid True; impossible date False | True, False | Pass |
| 5 (Summary) | Compute summary for 1 booking at `09:00-10:00` | `total_bookings=1`, peak `09:00-10:00` | Exact match | Pass |

---

## Team Member Contributions

| Student Name | Enrollment No. | Contribution |
| --- | --- | --- |
| Naman Nandan | S26CSEU0155 | Created `rooms.csv`/`bookings.csv` and implemented `data_handler.py` (CSV I/O, ID generator, date validation). |
| Akshit Negi | S26CSEU0163 | Built the `web/` interface (`index.html`, `style.css`, `script.js`) for the availability grid, form, and search table. |
| Montek Agrawal | S26CSEU0168 | Implemented `slot_analyzer.py` (clash checks, best-fit room suggestions, and peak-slot summary). |
| Ajist Vajpayee | S26CSEU0153 | Built `app.py` server routes and `test_booking_system.py` test cases. |

---

## Challenges Faced and Learning

1. **Duplicate IDs After Cancellation:** Generating IDs with `len(bookings) + 1` risked duplicate IDs after cancelling an older booking. `generate_booking_id()` fixes this by finding the highest numeric suffix and adding 1.
2. **Preventing Double-Bookings by the Same Student:** Checking `STUDENT_CLASH` before `ROOM_CLASH` ensures one student cannot hold two rooms in the same hour.
3. **Learning:** Modular Python functions and standard data structures (`tuple`, `dict`, `list`, `set`) keep the logic simple, testable, and easy to maintain.

---

## Conclusion and Future Improvements

The Campus Study Room and Lab Slot Booking System provides a clean, practical solution to campus room scheduling using core Python concepts and CSV storage.

**Future Improvements:** Supporting multi-hour consecutive bookings and optional user login.

---

## References / Acknowledgements

1. Python 3 Standard Library Documentation (`csv`, `datetime`, `http.server`, `json`): https://docs.python.org/3/
2. Bennett University — *Computational Thinking and Programming (2026CSAE100)* Course Notes.

**Declaration:** We confirm that we understand the submitted project and have acknowledged the external resources used during development.
