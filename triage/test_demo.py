import unittest
from demo import Evidence, recommend


class TriageTests(unittest.TestCase):
    def test_verified_rename(self):
        self.assertEqual(recommend(Evidence(True, True, True, True)), "Review the log check")

    def test_offline(self):
        self.assertEqual(recommend(Evidence(False, True)), "Check the lab")

    def test_human_review(self):
        for case in (Evidence(), Evidence(True, True, True, False),
                     Evidence(False, True, True, True), Evidence(False, False),
                     Evidence(True, False, True, True), Evidence(True, True, False, True)):
            with self.subTest(case=case):
                self.assertEqual(recommend(case), "Request human review")
