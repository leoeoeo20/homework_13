import unittest

from tags import normalize_tag


class NormalizeTagTests(unittest.TestCase):
    def test_trims_spaces_and_lowercases_tag(self) -> None:
        self.assertEqual(normalize_tag("  Python  "), "python")

    def test_keeps_internal_spaces(self) -> None:
        self.assertEqual(normalize_tag("  Data Science  "), "data science")


if __name__ == "__main__":
    unittest.main()
