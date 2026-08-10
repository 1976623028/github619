import unittest

from github619 import greet


class GreetingTests(unittest.TestCase):
    def test_default_greeting(self) -> None:
        self.assertEqual(greet(), "Hello, world!")

    def test_custom_greeting(self) -> None:
        self.assertEqual(greet("Copilot"), "Hello, Copilot!")

    def test_empty_name_uses_default_greeting(self) -> None:
        self.assertEqual(greet(""), "Hello, world!")

    def test_whitespace_name_uses_default_greeting(self) -> None:
        self.assertEqual(greet("   "), "Hello, world!")

    def test_none_name_uses_default_greeting(self) -> None:
        self.assertEqual(greet(None), "Hello, world!")

    def test_name_with_surrounding_whitespace_is_trimmed(self) -> None:
        self.assertEqual(greet("  Copilot  "), "Hello, Copilot!")


if __name__ == "__main__":
    unittest.main()
