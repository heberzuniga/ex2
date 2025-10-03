import unittest
from domain import reorder_point

class TestROP(unittest.TestCase):
    def test_typical(self):
        self.assertEqual(reorder_point(50, 2, 10, 1.65), 118)

    def test_lead_time_decimal(self):
        # lead_time 2.2 -> ceil 3
        self.assertEqual(reorder_point(40, 2.2, 8, 1.65), 149)

    def test_zero_daily_demand(self):
        self.assertGreaterEqual(reorder_point(0, 3.5, 12, 1.96), 0)

    def test_zero_sigma(self):
        # sin variabilidad -> solo demanda x lead time
        self.assertEqual(reorder_point(30, 1.2, 0, 1.65), 60)

if __name__ == "__main__":
    unittest.main()
