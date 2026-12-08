import unittest
from algorithms import overlaps, detect_conflicts, allocate_venues, schedule_events

class AlgorithmTests(unittest.TestCase):
    def test_overlap(self):
        self.assertTrue(overlaps("09:00", "11:00", "10:00", "12:00"))
        self.assertFalse(overlaps("09:00", "10:00", "10:00", "11:00"))

    def test_conflict_detection(self):
        events = [
            {"id": 1, "event_date": "2026-12-15", "start_time": "09:00", "end_time": "11:00"},
            {"id": 2, "event_date": "2026-12-15", "start_time": "10:00", "end_time": "12:00"},
            {"id": 3, "event_date": "2026-12-16", "start_time": "10:00", "end_time": "12:00"},
        ]
        self.assertEqual(detect_conflicts(events), [(1, 2)])

    def test_venue_allocation(self):
        events = [
            {"id": 1, "event_date": "2026-12-15", "start_time": "09:00", "end_time": "11:00", "attendees": 70, "priority": 3},
            {"id": 2, "event_date": "2026-12-15", "start_time": "10:00", "end_time": "12:00", "attendees": 100, "priority": 2},
        ]
        venues = [{"id": 1, "capacity": 80}, {"id": 2, "capacity": 120}]
        allocation, pending = allocate_venues(events, venues)
        self.assertEqual(len(allocation), 2)
        self.assertEqual(pending, [])
        self.assertNotEqual(allocation[1], allocation[2])

    def test_greedy_scheduler(self):
        events = [
            {"id": 1, "event_date": "2026-12-15", "start_time": "09:00", "end_time": "11:00", "priority": 1},
            {"id": 2, "event_date": "2026-12-15", "start_time": "10:00", "end_time": "12:00", "priority": 5},
        ]
        accepted, rejected = schedule_events(events)
        self.assertEqual([e["id"] for e in accepted], [2])
        self.assertEqual([e["id"] for e in rejected], [1])

if __name__ == "__main__":
    unittest.main()
