import unittest

import metfaces


class TestExamples(unittest.TestCase):
    def test_example_uses_output_dir(self):
        self.assertNotIn('--output=', metfaces._examples)
        self.assertIn('--output-dir', metfaces._examples)


if __name__ == '__main__':
    unittest.main()

