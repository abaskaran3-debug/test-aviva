import subprocess
import sys
import unittest
from pathlib import Path

from hello import get_greeting

HELLO_SCRIPT = Path(__file__).parent / "hello.py"


class HelloTest(unittest.TestCase):
    def test_get_greeting(self):
        self.assertEqual(get_greeting(), "Hello")

    def test_script_prints_hello(self):
        result = subprocess.run(
            [sys.executable, str(HELLO_SCRIPT)],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(result.stdout, "Hello\n")


if __name__ == "__main__":
    unittest.main()
