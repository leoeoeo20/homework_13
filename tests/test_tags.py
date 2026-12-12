import unittest

from tags import normalize_tag


class NormalizeTagTests(unittest.TestCase):
    def test_trims_spaces_and_lowercases_tag(self) -> None:
        self.assertEqual(normalize_tag("  Python  "), "python")

    def test_keeps_internal_spaces(self) -> None:
        self.assertEqual(normalize_tag("  Data Science  "), "data science")

    def test_trims_ascii_whitespace_around_non_empty_tag(self) -> None:
        self.assertEqual(normalize_tag("\t  Python \n"), "python")

    def test_strips_braille_blank_edges(self) -> None:
        # В условии невидимый Braille Blank (U+2800) используется
        # как видимый эквивалент пробела по краям тега.
        braille_blank = "\u2800"
        self.assertEqual(normalize_tag(f"{braille_blank}Python{braille_blank}"), "python")

    def test_raises_when_tag_is_empty_after_trim(self) -> None:
        with self.assertRaises(ValueError):
            normalize_tag(" \t\n ")


if __name__ == "__main__":
    unittest.main()
