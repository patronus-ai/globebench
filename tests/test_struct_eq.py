import unittest

from deterministic_grader import grade_detail, struct_eq


class StructEqNonFiniteStringTests(unittest.TestCase):
    def test_identical_nan_spelled_strings_are_equal(self):
        for s in ("Nan", "nan", "NaN", "inf", "-Infinity"):
            with self.subTest(s=s):
                self.assertTrue(struct_eq(s, s))

    def test_nan_spelled_names_match_in_records(self):
        gold = '[{"name": "Nan", "x": 1}]'
        pred = '[{"x": 1, "name": "Nan"}]'
        self.assertTrue(grade_detail(pred, gold).correct)

    def test_bare_nan_spelled_scalar_matches(self):
        self.assertTrue(grade_detail("Nan", "Nan").correct)

    def test_different_spellings_stay_distinct(self):
        self.assertFalse(struct_eq("Nan", "nan"))
        self.assertFalse(struct_eq("inf", "Infinity"))
        self.assertFalse(struct_eq("Nan", "inf"))

    def test_numeric_strings_still_compare_numerically(self):
        self.assertTrue(struct_eq("1.0", 1))
        self.assertTrue(struct_eq("100", "100.0"))
        self.assertFalse(struct_eq("100", "101"))


if __name__ == "__main__":
    unittest.main()
