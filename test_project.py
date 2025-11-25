import unittest
import pandas as pd
import numpy as np
import train as t

s = pd.read_csv("scores.csv", index_col=0)


class Checks(unittest.TestCase):
    def test_output(self):
        self.assertFalse(s.empty)

    def test_empty_keys(self):
        with self.assertRaises(ValueError):
            t.unique(pd.Series([], dtype=int))

    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            t.unique(pd.Series([1, 1]))

    def test_missing_keys(self):
        with self.assertRaises(ValueError):
            t.unique(pd.Series([np.nan]))

    def test_infinite_values(self):
        with self.assertRaises(ValueError):
            t.finite(np.array([np.inf]))

    def test_launch_count(self):
        self.assertTrue(len(t.load_missions())==4630)

    def test_first_year(self):
        self.assertTrue(t.parse_dates(t.load_missions()).min()==1957)

    def test_last_year(self):
        self.assertTrue(t.parse_dates(t.load_missions()).max()==2022)

    def test_decade(self):
        self.assertTrue(t.assign_decades(1999)==1990)

    def test_full_success(self):
        self.assertTrue(t.mark_success(t.load_missions()).sum()==4162)

    def test_operator_threshold(self):
        self.assertTrue(s.missions.min()>=100)

    def test_order(self):
        self.assertTrue(s.missions.is_monotonic_decreasing)

    def test_percentages(self):
        self.assertTrue(np.allclose(s.success_pct,s.successes/s.missions*100,atol=.0051))

    def test_coverage(self):
        self.assertTrue(pd.read_csv("periods.csv").missions.sum()==4630)

    def test_bar_scale(self):
        self.assertTrue(len(t.bar(100))==20)

    def test_report(self):
        self.assertTrue("1957" in t.Path("report.md").read_text())
