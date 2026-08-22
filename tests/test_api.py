import csv
import tempfile
import unittest
from pathlib import Path

from app.api import create_app


class TestGetCandidateEndpoint(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.csv_path = Path(self.tmp_dir.name) / "candidates.csv"
        with self.csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "name", "email", "position", "years_experience"])
            writer.writerow(["1", "Alice Johnson", "alice.johnson@example.com", "Software Engineer", "5"])

        self.app = create_app(str(self.csv_path))
        self.client = self.app.test_client()

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_get_candidate_found(self):
        response = self.client.get("/get_candidate/1")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["name"], "Alice Johnson")

    def test_get_candidate_not_found(self):
        response = self.client.get("/get_candidate/999")
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        self.assertIn("error", data)


if __name__ == "__main__":
    unittest.main()
