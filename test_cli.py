import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('apt-history-summary.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        self.check([], 'Start-Date: Monday\nInstall: abc (1)\nEnd-Date: Monday\nRemove: def (2)', 'Monday Install 1 abc\nunknown Remove 1 def')
        self.check([], 'Start-Date:\nUpgrade: xyz (1, 2)', 'unknown Upgrade 1 xyz')

    def test_json_lines(self):
        args = ['--jsonl']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='Start-Date: Monday\nRemove: bar (1), foo:amd64 (2)',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'date': 'Monday', 'action': 'Remove', 'packages': ['bar', 'foo']}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check([], 'Remove: abc:amd64 (1)', 'unknown Remove 1 abc')
        self.check([], 'Commandline: apt update', '')

if __name__ == '__main__':
    unittest.main()
