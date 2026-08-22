# Candidate API

A simple Flask web application exposing a `get_candidate` API endpoint backed
by candidate details loaded from a CSV file.

## Structure

- `app/candidate_app.py` — `CandidateApp` class that reads candidate records
  from a CSV file and looks them up by id.
- `app/api.py` — Flask application factory exposing `GET /get_candidate/<id>`.
- `data/candidates.csv` — sample candidate data.
- `tests/` — unit tests for both the `CandidateApp` class and the API.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python -m app.api
```

Then request a candidate:

```bash
curl http://127.0.0.1:5000/get_candidate/1
```

## Test

```bash
python -m unittest discover -s tests
```
