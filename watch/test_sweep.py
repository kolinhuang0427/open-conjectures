"""Offline fixtures for the ECCC year boundary. Run python -m unittest watch.test_sweep."""
import unittest

from watch.sweep import empty_eccc_year, records


class EcccYearTests(unittest.TestCase):
    def test_new_year(self):
        page = "<div>All reports in year 2027:\n<hr />\nNo reports available!</div>"
        self.assertTrue(empty_eccc_year("eccc-2027.html", page))
        self.assertFalse(empty_eccc_year("eccc-2026.html", page))
        self.assertFalse(empty_eccc_year("unrelated.html", page))
        for sample in ("", "No reports available!", page + " TR27-001", page + '<div id="box">'):
            self.assertFalse(empty_eccc_year("eccc-2027.html", sample))

    def test_reverse_order(self):
        head = "All reports in year 2026:<hr />"
        reports = ['<div id="box">TR26-001 First</div>', '<div id="box">TR26-002 Last</div>']
        foot = '<small>ISSN 1433-8092 | <a href="/static/website/imprint">Imprint</a></small>'
        for ordering in (reports, reports[::-1]):
            page = head + "".join(ordering) + foot
            self.assertEqual(dict(records("eccc-2026.html", page, [])),
                             {"TR26-001": "TR26-001 First", "TR26-002": "TR26-002 Last"})

    def test_malformed_listing(self):
        with self.assertRaises(ValueError):
            list(records("eccc-2027.html", '<div id="box">TR26-383 Wrong year</div>', []))
