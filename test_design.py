import unittest
import tempfile
from unittest.mock import patch
from design import design, FIXTURES


class Repair(unittest.TestCase):
    def setUp(self):
        self.folder = self.enterContext(tempfile.TemporaryDirectory())

    @patch("design.propose", side_effect=FIXTURES)
    def test_feedback(self, model):
        part, log = design("mock", "two holes", self.folder)
        self.assertIn(log[0]["feedback"], model.call_args.args[0][-1]["content"])
        self.assertAlmostEqual(part["removed_percent"], 26.49204, places=4)

    @patch("design.propose", return_value="invalid")
    def test_exhaustion(self, model):
        part, log = design("mock", "impossible", self.folder)
        self.assertIsNone(part)
        self.assertEqual(len(log), 3)
