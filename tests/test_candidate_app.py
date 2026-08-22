import csv
import tempfile
import unittest
from pathlib import Path

from app.candidate_app import CandidateApp


class TestCandidateApp(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.csv_path = Path(self.tmp_dir.name) / "candidates.csv"
        with self.csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "name", "email", "position", "years_experience"])
            writer.writerow(["1", "Alice Johnson", "alice.johnson@example.com", "Software Engineer", "5"])
            writer.writerow(["2", "Bob Smith", "bob.smith@example.com", "Data Scientist", "3"])

        self.candidate_app = CandidateApp(str(self.csv_path))

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_load_candidates_populates_records(self):
        self.assertEqual(len(self.candidate_app.all_candidates()), 2)

    def test_get_candidate_returns_matching_record(self):
        candidate = self.candidate_app.get_candidate("1")
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["name"], "Alice Johnson")
        self.assertEqual(candidate["position"], "Software Engineer")

    def test_get_candidate_accepts_int_id(self):
        candidate = self.candidate_app.get_candidate(2)
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["name"], "Bob Smith")

    def test_get_candidate_returns_none_for_missing_id(self):
        self.assertIsNone(self.candidate_app.get_candidate("999"))

    def test_missing_csv_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            CandidateApp(str(Path(self.tmp_dir.name) / "does_not_exist.csv"))


if __name__ == "__main__":
    unittest.main()
