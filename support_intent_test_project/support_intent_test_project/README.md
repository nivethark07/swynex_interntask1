# Support Intent & Test Case Dashboard

A reproducible, local project for the AI Internship Task 01: **Define support intents and test cases**.

## What is included
- `app.py` — premium dark-purple Streamlit dashboard with KPI cards, interactive Plotly charts, filters, and data tables.
- `data/practice-data.json` — original 24-record practice input supplied for the task.
- `data/data-dictionary.csv` — supplied field dictionary.
- `data/validation-template-original.csv` — untouched validation template.
- `outputs/intent-matrix.csv` — grouped intents, expected answers/actions, and abstention rules.
- `outputs/reviewed-practice-data.csv` — working output retaining the five source fields and adding review metadata.
- `outputs/validation-results.csv` — three validation cases with expected, observed, pass/fail, and evidence.
- `src/intent_engine.py` — deterministic intent lookup and abstention logic.
- `tests/test_intent_engine.py` — automated unit tests.

## Source data and assumptions
The supplied practice input contains 24 fictional records and five fields: `case_id`, `intent`, `question`, `reference_answer`, and `expected_action`. The data contains three repeating intents: password reset, billing question, and unknown request (8 records each). Values and field names are preserved; `case_id` is treated as text.

The task brief names `practice-data.csv`; the provided machine-readable practice input was `mock-input.json`, so that exact input is preserved as `data/practice-data.json`. No external or real customer data is used.

## Setup
Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit (normally http://localhost:8501).

## Run automated tests
```bash
python -m unittest discover -s tests -v
```

## Original-to-output workflow
1. Preserve the supplied JSON, dictionary, and validation template in `data/`.
2. Load the 24 records without renaming source fields or changing source values.
3. Group records by the supplied `intent` field.
4. Define expected answer/action and abstention rules in `outputs/intent-matrix.csv`.
5. Add review metadata to a separate working copy in `outputs/reviewed-practice-data.csv`.
6. Validate a normal case, an empty-question case, and a third-party-record constraint case. Results are recorded in `outputs/validation-results.csv`.
7. Review the dashboard and run unit tests to reproduce the checks.

## Validation summary
All three documented checks pass. T02 is a clearly labelled synthetic empty-question test because the source dataset does not contain a blank-question record. T03 uses the supplied unknown-request scenario to demonstrate safe abstention.

## Limitations
- This is a simulated knowledge-assistant exercise, not a production support bot.
- Intent classification uses the supplied intent labels; it is not a trained ML/NLP classifier.
- The sample contains only three intent categories and repeated question patterns.
- No real account lookup, billing system, authentication, or customer data is accessed.
- The dashboard's sample response is grounded only in the provided reference answers.
