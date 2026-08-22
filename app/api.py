import os

from flask import Flask, jsonify

from app.candidate_app import CandidateApp

DEFAULT_CSV_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "candidates.csv"
)


def create_app(csv_path: str = DEFAULT_CSV_PATH) -> Flask:
    app = Flask(__name__)
    app.config["candidate_app"] = CandidateApp(csv_path)

    @app.route("/get_candidate/<candidate_id>", methods=["GET"])
    def get_candidate(candidate_id):
        candidate = app.config["candidate_app"].get_candidate(candidate_id)
        if candidate is None:
            return jsonify({"error": f"Candidate '{candidate_id}' not found"}), 404
        return jsonify(candidate), 200

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
