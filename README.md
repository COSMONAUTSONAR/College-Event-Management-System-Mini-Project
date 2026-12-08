# CampusConnect — College Event Management System

A Design and Analysis of Algorithms (DAA) mini-project that manages college events and allocates venues while avoiding time clashes and capacity violations.

## Features
- Add events with date, time interval, expected attendance and priority.
- Add venues with seating capacity.
- Greedy venue allocation: chooses the smallest suitable free venue.
- Interval overlap checking to prevent two events from using the same venue at the same time.
- Demo dataset and SQLite persistence.
- Reports events that could not be allocated because of capacity or venue-time constraints.

## DAA concepts
1. **Interval overlap detection:** two intervals overlap iff `start1 < end2` and `start2 < end1`.
2. **Greedy scheduling:** process higher-priority events first; ties are resolved by earlier finish time.
3. **Capacity-aware venue allocation:** among available venues large enough for an event, select the smallest.
4. **Complexity:** conflict detection is O(n²) in the worst case. The straightforward venue allocator is O(E·V·A), where E is events, V is venues and A is the number of already allocated events checked per candidate; sorting adds O(E log E + V log V).

The priority-based selection is a practical heuristic. It is not claimed to solve the general weighted interval scheduling problem optimally.

## Requirements
- Python 3.9+
- Flask 3.x

## Run (Windows PowerShell)
```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## First run
Click **Load Demo Data**, then **Run Scheduler**. You can also add your own events and venues.

## Tests
```powershell
python -m unittest discover -s tests -v
```

## Project structure
```text
College_Event_Management_System/
├── app.py
├── algorithms.py
├── database.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── tests/
    └── test_algorithms.py
```

## Scope and limitations
This is an academic prototype. It does not include authentication, online payments, email notifications, or multi-day event resource booking. The scheduler uses a greedy heuristic rather than an exact global optimizer.
