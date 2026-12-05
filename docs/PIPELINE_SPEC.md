# Hiring Funnel Pipeline — Spec

> **How to use this template**
> - Replace everything in `[brackets]`. Delete the `> 💡` hints when you're done.
> - Every hint has a **"Think about"** question. Those are the questions interviewers ask, so answer them here first.
> - If you don't know an answer, write `OPEN QUESTION:` and what you're unsure about. Claude will propose an option and record it in Section 9. Don't guess silently.
> - Aim for about 1–2 pages. Clear beats complete.

**Author:** [your name]  **Date:** [date]  **Status:** Draft / Ready to build

---

## 1. Purpose — why this exists

[Two or three sentences: who uses the output, and what decision it helps them make.]

> 💡 Example: "Recruiting leads can't see where candidates drop out of the hiring process because data is spread across exports that don't agree. This pipeline produces one trusted source for funnel metrics so leads can decide where to put their recruiting effort."
> **Think about:** What breaks for the business if this pipeline doesn't exist?

**Success looks like:** [one measurable outcome, e.g. "the funnel dashboard numbers match a manual count to within 1%"]

---

## 2. Source data

| Source | Format | Arrives how often | Key fields | Known problems |
|---|---|---|---|---|
| Candidates (existing `data/candidates.csv`) | CSV | [daily batch?] | id, name, email, position, years_experience | [e.g. duplicates by email, missing experience] |
| Applications / stage events | [CSV / JSON] | [ ] | [candidate_id, job_id, stage, event_ts, source] | [e.g. mixed date formats, stage names spelled differently] |
| Jobs / requisitions | [ ] | [ ] | [job_id, title, department, opened_date] | [ ] |
| [add or remove rows] | | | | |

> 💡 Claude will **generate synthetic messy data** matching this table, so the "Known problems" column is what makes the project realistic. List 2–3 problems per source.
> **Think about:** What happens if the same file arrives twice? What if a file is late?

---

## 3. Bronze layer — raw, as received

**Rule:** load the data exactly as it arrives. Don't clean or filter it.

- Tables: [e.g. `bronze_candidates`, `bronze_applications`, `bronze_jobs`]
- Extra columns added to every row: [e.g. `_ingested_at`, `_source_file`, `_batch_id`]
- Load mode: [append-only / overwrite]
- Duplicate files: [how to detect and handle a file that's loaded twice]

> **Think about:** Why keep bad data at all instead of cleaning it on the way in? (Hint: replaying the data later, auditing, debugging.)

---

## 4. Silver layer — cleaned and conformed

**Rule:** one clean, trustworthy row for each real-world thing.

### 4a. Cleaning rules

| Rule | Applies to | What happens to rows that fail |
|---|---|---|
| [Emails lowercased and trimmed] | candidates | [fix] |
| [Duplicate candidates merged on email; most recent record wins] | candidates | [keep latest, drop others] |
| [Dates parsed to ISO; unparseable → reject] | applications | [quarantine] |
| [Stage names mapped to a fixed list: Applied → Screen → Interview → Offer → Hired / Rejected] | applications | [unknown stage → quarantine] |
| [years_experience between 0 and 50] | candidates | [set to null + flag?] |
| [add your own] | | |

### 4b. Quarantine
- Bad rows go to: [e.g. `silver_quarantine` with a `reason` column]
- Alert threshold: [e.g. "fail the run if more than 10% of rows are quarantined"]

> **Think about:** Drop, fix, or quarantine? For each rule, why that choice? This is a top interview question.

### 4c. Output tables
- [ `silver_candidates` — one row per unique candidate ]
- [ `silver_application_events` — one row per stage change ]
- [ `silver_jobs` ]

---

## 5. Gold layer — business-ready

**Rule:** answer specific business questions. Each table should exist because someone asks its question.

| Table | Question it answers | Grain (what one row is) | Key metrics |
|---|---|---|---|
| [`gold_funnel_by_job`] | [Where do candidates drop out?] | [one row per job per stage] | [count, conversion % to next stage] |
| [`gold_time_to_hire`] | [How long does hiring take?] | [one row per job] | [median days Applied → Hired] |
| [`gold_source_effectiveness`] | [Which sourcing channel produces hires?] | [one row per source] | [applicants, hires, hire rate] |

> **Think about:** Define each metric precisely. For example, does "conversion" count candidates who are still in progress? An unclear metric definition is the most common gold-layer bug.

---

## 6. Serving

- [ ] Add API endpoint(s) to the existing Flask app: [e.g. `GET /metrics/funnel?job_id=…`]
- [ ] [Optional: simple HTML dashboard / CSV export]

---

## 7. Technical choices

| Choice | Default (keep unless you have a reason) | Your call |
|---|---|---|
| Engine | DuckDB (local file, no cloud setup) | [ ] |
| Language | Python + SQL | [ ] |
| How the pipeline runs | One command: `make pipeline` | [ ] |
| Rebuild strategy | Full rebuild of silver + gold on each run | [or incremental?] |
| Target platform later | [Databricks / Snowflake / BigQuery / none] | [ ] |

---

## 8. Definition of done

- [ ] `make pipeline` runs end-to-end on generated data with no errors
- [ ] Tests cover each silver cleaning rule and each gold metric
- [ ] Re-running the pipeline produces the same results (it's idempotent)
- [ ] Quarantine count and reasons are printed at the end of each run
- [ ] README explains how to run it and shows the layer diagram
- [ ] [your own criterion]

**Out of scope (for now):** [e.g. orchestration tools like Airflow, real-time streaming, authentication]

---

## 9. Decision log *(Claude fills this in during the build. You review it.)*

| # | Decision | Options considered | Why this one | Reviewed by you? |
|---|---|---|---|---|
| 1 | | | | ☐ |

> 💡 Each reviewed row is raw material for a STAR story. Challenge any decision you couldn't defend in an interview.
