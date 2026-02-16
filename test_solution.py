import unittest
from solution import hello_world


class TestHelloWorld(unittest.TestCase):
    def test_hello_world_returns_correct_string(self):
        """Test that hello_world returns 'Hello, World!'"""
        self.assertEqual(hello_world(), "Hello, World!")

    def test_hello_world_returns_string_type(self):
        """Test that hello_world returns a string"""
        self.assertIsInstance(hello_world(), str)


if __name__ == "__main__":
    unittest.main()
