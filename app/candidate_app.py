import csv
from pathlib import Path
from typing import Dict, Optional


class CandidateApp:
    """Loads job candidate records from a CSV file and looks them up by id."""

    def __init__(self, csv_path: str):
        self.csv_path = csv_path
        self._candidates: Dict[str, dict] = {}
        self.load_candidates()

    def load_candidates(self) -> None:
        path = Path(self.csv_path)
        if not path.exists():
            raise FileNotFoundError(f"CSV file not found: {self.csv_path}")

        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            self._candidates = {row["id"]: row for row in reader}

    def get_candidate(self, candidate_id: str) -> Optional[dict]:
        return self._candidates.get(str(candidate_id))

    def all_candidates(self) -> Dict[str, dict]:
        return dict(self._candidates)
