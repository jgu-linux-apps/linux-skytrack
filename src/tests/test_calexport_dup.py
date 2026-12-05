import json
import os
import tempfile
import unittest
from types import SimpleNamespace

from skytrack import calexport


def leg(o, d, day):
    return SimpleNamespace(trip=SimpleNamespace(origin=o, dest=d, dep_date=day))


class DuplicateTest(unittest.TestCase):
    def test_match_by_route_and_day(self):
        ics = ("BEGIN:VCALENDAR\r\nBEGIN:VEVENT\r\nUID:X\r\nSUMMARY:✈ GDN → CFU · FR 123\r\n"
               "DTSTART;TZID=Europe/Warsaw:20270616T061000\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n")
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump({"objects": {"cal": {"a.ics": ["etag", ics]}}}, f)
        try:
            legs = [leg("GDN", "CFU", "2027-06-16"), leg("CFU", "GDN", "2027-06-26"), leg("GDN", "CFU", "2027-06-17")]
            self.assertEqual(calexport.already_added(legs, f.name), legs[:1])
        finally:
            os.unlink(f.name)

    def test_missing_cache(self):
        self.assertEqual(calexport.already_added([leg("A", "B", "2027-01-01")], "/nonexistent"), [])


if __name__ == "__main__":
    unittest.main()
