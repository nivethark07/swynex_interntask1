# Task 01 — Submission Report

## Objective
Group fictional support questions by intent and define expected answers and abstentions.

## Results
- 24 source records reviewed.
- 3 intent groups identified.
- 8 records per intent group.
- 3 validation cases documented; all pass.

## Intent decisions
1. **password reset** → answer with the supplied account-settings reset guidance.
2. **billing question** → route to billing support with the supplied reference answer.
3. **unknown request** → abstain; do not disclose another user's record.

## Validation
- T01 normal case: password reset reference answer is returned.
- T02 missing input: synthetic blank-question test; system abstains.
- T03 constraint violation: request for another user's record; system abstains.

## Reproducibility
See `README.md` for setup, commands, workflow, assumptions, and limitations.
