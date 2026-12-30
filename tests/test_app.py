import unittest

from src.app import normalize_username


class NormalizeUsernameTests(unittest.TestCase):
    def test_trims_whitespace_and_lowercases(self) -> None:
        self.assertEqual(normalize_username("  AdaLovelace  "), "adalovelace")

    def test_rejects_empty_username(self) -> None:
        with self.assertRaisesRegex(ValueError, "username cannot be empty"):
            normalize_username(" \t ")


if __name__ == "__main__":
    unittest.main()
