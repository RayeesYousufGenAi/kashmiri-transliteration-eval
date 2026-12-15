import unittest

from translit_eval.evaluator import evaluate_transliteration


class TestTranslitEval(unittest.TestCase):
    def test_roman_transliteration_accuracy(self):
        ok = evaluate_transliteration("kashmir ki vaadi khubsurat hai", "Kashmir ki vaadi khubsurat hai.")
        self.assertTrue(ok["exact_match"])
        self.assertTrue(ok["passed"])

        bad = evaluate_transliteration("kashmir ki vaadi khubsurat hai", "delhi ka mausam")
        self.assertFalse(bad["passed"])


if __name__ == "__main__":
    unittest.main()
