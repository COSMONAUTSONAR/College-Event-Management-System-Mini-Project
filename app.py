from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db
from algorithms import schedule_events, allocate_venues, detect_conflicts

app = Flask(__name__)
app.secret_key = "change-this-demo-secret"
init_db()

@app.route("/")
def index():
    db = get_db()
    events = db.execute("""
        SELECT e.*, v.name AS venue_name
        FROM events e LEFT JOIN venues v ON e.venue_id=v.id
        ORDER BY e.event_date, e.start_time
    """).fetchall()
    venues = db.execute("SELECT * FROM venues ORDER BY capacity DESC").fetchall()
    return render_template("index.html", events=events, venues=venues)

@app.route("/events/add", methods=["POST"])
def add_event():
    title = request.form.get("title", "").strip()
    date = request.form.get("event_date", "")
    start = request.form.get("start_time", "")
    end = request.form.get("end_time", "")
    attendees = request.form.get("attendees", type=int)
    priority = request.form.get("priority", type=int, default=1)
    if not title or not date or not start or not end or not attendees or attendees < 1:
        flash("Please provide valid event details.", "error")
        return redirect(url_for("index"))
    if end <= start:
        flash("End time must be later than start time.", "error")
        return redirect(url_for("index"))
    db = get_db()
    db.execute("""INSERT INTO events(title,event_date,start_time,end_time,attendees,priority)
                  VALUES(?,?,?,?,?,?)""", (title,date,start,end,attendees,priority))
    db.commit()
    flash("Event added. Run the scheduler to allocate a venue.", "success")
    return redirect(url_for("index"))

@app.route("/venues/add", methods=["POST"])
def add_venue():
    name = request.form.get("name", "").strip()
    capacity = request.form.get("capacity", type=int)
    if not name or not capacity or capacity < 1:
        flash("Enter a venue name and positive capacity.", "error")
    else:
        db = get_db()
        db.execute("INSERT INTO venues(name,capacity) VALUES(?,?)", (name,capacity))
        db.commit()
        flash("Venue added.", "success")
    return redirect(url_for("index"))

@app.route("/schedule", methods=["POST"])
def run_schedule():
    db = get_db()
    events = [dict(r) for r in db.execute("SELECT * FROM events ORDER BY event_date,start_time").fetchall()]
    venues = [dict(r) for r in db.execute("SELECT * FROM venues ORDER BY capacity").fetchall()]
    allocations, unscheduled = allocate_venues(events, venues)
    db.execute("UPDATE events SET venue_id=NULL, scheduled=0")
    for event_id, venue_id in allocations.items():
        db.execute("UPDATE events SET venue_id=?, scheduled=1 WHERE id=?", (venue_id,event_id))
    db.commit()
    conflicts = detect_conflicts(events, venues)
    flash(f"Scheduling complete: {len(allocations)} event(s) allocated, {len(unscheduled)} event(s) need attention.", "success")
    return redirect(url_for("index"))

@app.route("/demo/reset", methods=["POST"])
def reset_demo():
    db = get_db()
    db.execute("DELETE FROM events")
    db.execute("DELETE FROM venues")
    db.executemany("INSERT INTO venues(name,capacity) VALUES(?,?)", [
        ("Auditorium", 300), ("Seminar Hall", 120), ("Lab Block Hall", 80), ("Open Air Theatre", 250)
    ])
    db.executemany("""INSERT INTO events(title,event_date,start_time,end_time,attendees,priority)
                      VALUES(?,?,?,?,?,?)""", [
        ("Tech Symposium", "2026-12-15", "09:00", "12:00", 220, 5),
        ("AI Workshop", "2026-12-15", "10:00", "13:00", 70, 4),
        ("Cultural Meet", "2026-12-15", "14:00", "17:00", 180, 3),
        ("Coding Contest", "2026-12-16", "09:00", "12:00", 100, 5),
        ("Robotics Demo", "2026-12-16", "11:00", "14:00", 90, 2)
    ])
    db.commit()
    flash("Demo data loaded. Click Run Scheduler.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
