# SPDX-License-Identifier: Apache-2.0
import io
import unittest
from compare import compare, read_rows

class RegressionTests(unittest.TestCase):
    def test_fixture(self):
        with open("fixtures/baseline.csv", newline="") as f:
            before = read_rows(f)
        with open("fixtures/candidate.csv", newline="") as f:
            after = read_rows(f)
        report = compare(before, after)
        self.assertEqual((report["baseline_rows"], report["candidate_rows"]), (2, 2))
        self.assertEqual(report["candidate_minus_baseline"], "-0.75")
        self.assertEqual([row["order_id"] for row in report["changed"]], ["A-102"])

    def test_offsetting_change(self):
        result = compare({"A": 100, "B": 200}, {"A": 200, "B": 100})
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["candidate_minus_baseline"], "0.00")

    def test_identical(self):
        self.assertEqual(compare({"A": 1}, {"A": 1})["status"], "PASS")

    def test_key_changes(self):
        result = compare({"A": 100}, {"B": 100})
        self.assertEqual((result["removed"], result["added"]), (["A"], ["B"]))

    def test_invalid_inputs(self):
        for payload in ["A,1.234", "A,NaN", "A,", "A,-\n", "A,1\nA,1", "A,1,extra", ""]:
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                read_rows(io.StringIO("order_id,amount\n" + payload))

if __name__ == "__main__":
    unittest.main()
