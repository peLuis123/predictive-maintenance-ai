import unittest
import pandas as pd
from models_local import remaining, features, SENSORS

class ModelTests(unittest.TestCase):
    def test_separate_engines(self):
        df = pd.DataFrame({"unit": [1, 1, 2, 2, 2], "cycle": [1, 2, 1, 2, 3]})
        self.assertEqual(remaining(df).tolist(), [1, 0, 2, 1, 0])

    def test_no_leakage(self):
        row = dict.fromkeys(SENSORS, 1)
        row.update({"Type": "L", "Machine failure": 1, "RNF": 1, "UDI": 23})
        x = features(pd.DataFrame([row]))
        self.assertEqual(set(x), set(SENSORS + ["delta_K", "power_W", "type_L", "type_M", "type_H"]))
