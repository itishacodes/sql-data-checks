import unittest
import checks


class ChecksTest(unittest.TestCase):
    def test_finds_each_planted_problem(self):
        r = checks.run(checks.load_sample())
        self.assertEqual(r["duplicate_emails"], [("ravi@example.com", 2)])
        self.assertEqual(r["missing_customer_details"], [(3,), (5,)])
        self.assertEqual(r["orphan_orders"], [(103, 9)])
        self.assertEqual(r["invalid_amounts"], [(102, -40.0), (104, None)])
        self.assertEqual(r["unknown_status"], [(105, "shiped")])

    def test_clean_data_passes(self):
        db = checks.load_sample()
        db.execute("DELETE FROM customers")
        db.execute("DELETE FROM orders")
        self.assertFalse(any(checks.run(db).values()))


if __name__ == "__main__":
    unittest.main()
