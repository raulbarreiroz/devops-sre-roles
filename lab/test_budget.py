import unittest
from decimal import Decimal
from budget import request_budget
class BudgetTests(unittest.TestCase):
    def test_healthy(self):
        r = request_budget(9995,10000,"0.999")
        self.assertEqual(r["remaining"], Decimal("5"))
        self.assertFalse(r["exhausted"])
    def test_exhausted_and_invalid(self):
        self.assertTrue(request_budget(9990,10000,"0.999")["exhausted"])
        self.assertLess(request_budget(9989,10000,"0.999")["remaining"],0)
        with self.assertRaises(ValueError):
            request_budget(10,0,"0.999")
if __name__ == "__main__":
    unittest.main()
