import unittest
import pandas as pd
import numpy as np
import train as t

s = pd.read_csv("scores.csv", index_col=0)


class Checks(unittest.TestCase):
    def test_output(self):
        self.assertFalse(s.empty)
