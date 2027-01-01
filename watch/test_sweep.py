"""Offline fixtures for feed parsing and coverage. Run python -m unittest watch.test_sweep."""
import unittest

from watch.sweep import empty_eccc_year, identifiers, records, sources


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


class ReferenceTests(unittest.TestCase):
    def test_numeric_search_term_linked_to_hexagon(self):
        body = "[2612.11811](https://hexagonmath.org/2612.11811v1)"
        self.assertEqual(list(identifiers(body)), ["hexagon:2612.11811"])
        self.assertEqual(list(identifiers(body + " arXiv:2612.11811")),
                         ["hexagon:2612.11811", "arxiv:2612.11811"])

    def test_legacy_arxiv_categories(self):
        body = ("arXiv:quant-ph/9808030v2 https://arxiv.org/abs/math/9702229 "
                "arXiv:2611.05250v1 hexagon:2611.05250v1 somepathmath/9702229")
        refs = list(identifiers(body))
        self.assertEqual(refs, ["arxiv:quant-ph/9808030", "arxiv:math/9702229",
                                "arxiv:2611.05250", "hexagon:2611.05250"])
        entries = [("drafts/test", [], [("id", ref) for ref in refs])]
        query = dict(sources(entries, 2027))["watch-arxiv-references.xml"]
        self.assertTrue(query.endswith("id_list=2611.05250,math/9702229,quant-ph/9808030&max_results=100"))
