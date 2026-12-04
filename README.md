# LRC (Learning Resource Center) Room & GD Slot Booking System

Course: Computational Thinking and Programming (2026CSAE100)  
Institution: Bennett University, School of Computer Science Engineering and Technology  
Batch / Section: Batch 5 / Section 3  
Academic Year: 2026-27  

## Overview

A simple Python application (using built-in `http.server` and CSV files) to manage Learning Resource Center (LRC) GD rooms, PhD rooms, and computer lab slot bookings. Students can check room capacities, view a daily availability grid, book or cancel slots, search existing bookings, and view peak-hour usage summary.

Computational features included:
1. **Clash Detection:** Prevents room double-bookings and blocks the same student from booking two rooms in the same slot.
2. **Best-Fit Room Suggestion:** When a room is occupied or too small, suggests free rooms that fit the group size ordered by smallest extra seats (`capacity - group_size`).
3. **Peak Slot Summary:** Computes total bookings, unique students, and the busiest time slot.

## Project Structure

```text
campus_room_booking/
├── app.py                   # Built-in Python web server & API routes
├── data_handler.py          # CSV load/save, ID generation, and date check
├── slot_analyzer.py         # Clash detection, best-fit suggestion, summary
├── test_booking_system.py   # 5 automated test cases
├── web/
│   ├── index.html           # Web interface
│   ├── style.css            # Layout and styling
│   └── script.js            # Grid, form, search, and cancel actions
├── data/
│   ├── rooms.csv            # Campus rooms and capacities
│   └── bookings.csv         # Booking records
└── docs/
    ├── Project_Report.md
    ├── Project_Report.html
    ├── Presentation_Slides.md
    └── Presentation_Slides.html
```

## How to Run

1. Open Terminal in the `campus_room_booking` folder.
2. Start the web app (opens `http://127.0.0.1:8000` in your browser):
   ```bash
   python3 app.py
   ```
3. Run the automated tests:
   ```bash
   python3 test_booking_system.py
   ```

## Team Members

| Role / Module | Student Name | Enrollment No. |
| --- | --- | --- |
| `data_handler.py` & CSV Setup | Naman Nandan | S26CSEU0155 |
| `web/` Interface & Search | Akshit Negi | S26CSEU0163 |
| `slot_analyzer.py` (Clash & Suggestions) | Montek Agrawal | S26CSEU0168 |
| `app.py` Integration & Testing | Ajist Vajpayee | S26CSEU0153 |
