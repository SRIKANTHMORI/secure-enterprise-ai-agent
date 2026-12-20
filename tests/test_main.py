
import unittest

from src.main import generate_response


class TestAIAgent(unittest.TestCase):

    def test_generate_response(self):
        result = generate_response("Srikanth")

        self.assertIn("Hello Srikanth", result)
        self.assertIn("Secure Enterprise AI Agent", result)


if __name__ == "__main__":
    unittest.main()
