"""Core DAA algorithms for event scheduling and venue allocation."""

def overlaps(a_start, a_end, b_start, b_end):
    """Two intervals overlap when each starts before the other ends."""
    return a_start < b_end and b_start < a_end

def detect_conflicts(events, venues=None):
    """Return pairs of events on the same date whose time intervals overlap."""
    conflicts = []
    ordered = sorted(events, key=lambda e: (e["event_date"], e["start_time"]))
    for i, first in enumerate(ordered):
        for second in ordered[i + 1:]:
            if second["event_date"] != first["event_date"]:
                break
            if overlaps(first["start_time"], first["end_time"],
                        second["start_time"], second["end_time"]):
                conflicts.append((first["id"], second["id"]))
    return conflicts

def schedule_events(events):
    """
    Greedy interval scheduling: prioritize higher-priority events, then earlier
    finish times. This selects a maximum compatible subset only under the
    classic equal-value interval-scheduling objective; here priority is a
    practical ordering policy, not a proof of globally optimal weighted selection.
    """
    ordered = sorted(events, key=lambda e: (-e.get("priority", 1),
                                             e["end_time"], e["start_time"]))
    accepted = []
    rejected = []
    for event in ordered:
        clash = any(x["event_date"] == event["event_date"] and
                    overlaps(x["start_time"], x["end_time"],
                             event["start_time"], event["end_time"])
                    for x in accepted)
        (rejected if clash else accepted).append(event)
    return accepted, rejected

def allocate_venues(events, venues):
    """
    Greedy capacity-aware allocation. For each event in priority/earliest-finish
    order, choose the smallest available venue with sufficient capacity.
    Venue availability is checked against already allocated events.
    """
    ordered = sorted(events, key=lambda e: (-e.get("priority", 1),
                                             e["event_date"], e["start_time"]))
    venues_sorted = sorted(venues, key=lambda v: v["capacity"])
    allocations = {}
    placed = []
    unscheduled = []
    for event in ordered:
        candidates = [v for v in venues_sorted if v["capacity"] >= event["attendees"]]
        chosen = None
        for venue in candidates:
            busy = any(p["venue_id"] == venue["id"] and
                       p["event_date"] == event["event_date"] and
                       overlaps(p["start_time"], p["end_time"],
                                event["start_time"], event["end_time"])
                       for p in placed)
            if not busy:
                chosen = venue
                break
        if chosen:
            allocations[event["id"]] = chosen["id"]
            placed.append({**event, "venue_id": chosen["id"]})
        else:
            unscheduled.append(event["id"])
    return allocations, unscheduled
