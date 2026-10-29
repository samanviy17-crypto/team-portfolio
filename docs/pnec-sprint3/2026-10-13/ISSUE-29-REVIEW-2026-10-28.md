# Issue #29 technical follow-up — October 28, 2026

Status: **OPEN / In Progress; not ready to close.** This is AI-assisted technical
verification and preparation, not Samanvi's personal tracing, explanation, timed
results, reflection, or Create submission.

## Inspection and scope

- Repository `samanviy17-crypto/team-portfolio`, branch `team-capstone`, HEAD
  `e5715fdcd0e5f879fe4106a4a6ca31d31db06b6a` plus pre-existing worktree changes.
  Tests certify this worktree, not a pristine checkout of HEAD.
- Read [issue #29](https://github.com/samanviy17-crypto/team-portfolio/issues/29)
  and its published engineering evidence. The API returned issue state `open`,
  assigned to `samanviy17-crypto`, and no issue comments. The body explicitly
  keeps personal-learning acceptance pending. No remote issue or board was edited.
- Inspected `evaluate_preparedness`, `assessment`, `household_dict`, question
  collection, quiz routes, database model, frontend `quiz(parent)` and request
  worker, existing backend/browser tests, report and trace tables.
- Confirmed the historical
  [published traces](https://github.com/samanviy17-crypto/team-portfolio/blob/04623ad77e526026ed456802bf1558a2ac5f91ce/docs/pnec-sprint3/2026-10-13/QUIZ-TRACES.md)
  through the GitHub connector. Existing code/test publication is recorded in
  `b8bae21`; documentation publication is `04623ad`. Do not repeat the older
  pre-publication snapshot's claim that all engineering evidence is unpublished.
- No scoring, ordering, API validation, or persistence defect was found. No
  production code was changed or refactored. The new focused browser regression
  makes 0/50/100 reload checks repeatable without running the historical capture
  script, which would overwrite existing screenshots and evidence.

## Acceptance audit

| Criterion | Current evidence / remaining work |
| --- | --- |
| Inspect procedure, collection, validation and callers | Completed; [review aid](ISSUE-29-ALGORITHM-REVIEW.md) maps the actual calls. No remaining duplicated scoring branch was identified. |
| Meaningful procedure parameters | Already implemented and published. Answers affect count; question records affect denominator/order; limit affects tip count. Personal ownership/unaided explanation remains pending. |
| 0%, 50%, 100%, ordered recommendations | Existing backend tests and fresh browser/API/SQLite checks passed. |
| Invalid values, missing/unknown keys | Existing tests cover seven nonboolean values, missing keys, extra keys, and an empty answer dictionary. HTTP 400; saved answers remain protected. |
| Relevant limits and empty collection | Existing tests pass for custom questions, limit 0/1/default 3, empty questions and all 1,024 boolean combinations. Additional direct assertions checked limits 0, 1, 3 and 20. |
| No frontend/persistence regression | Focused browser checks passed at all three scores, including real validation error display. Account/profile regression suites passed. |
| Manual traces match actual outputs | Published agent verification tables match the current 0/50/100 outputs. Student manual traces are still uncompleted. |
| Before/after timed practice and errors | [Blank worksheet](ISSUE-29-TRACING-PRACTICE.md) prepared. No student times, errors or improvement claimed. |
| Owned evidence, reflection and review | Existing published commit/evidence links are available. Samanvi must establish her actual contribution, explain the algorithm, complete practice/reflection and obtain actual review feedback. |
| Closure | Requires Samanvi's personal work and explicit approval. No closure or status change was performed. |

## Executed commands and actual results

Run from the repository root unless a `cd` is shown. Python bytecode and pytest
cache writes were disabled. Backend fixtures use isolated SQLite. Browser suites
use disposable databases/servers and redirect API requests away from the existing
8425 backend; external browser services are blocked. Existing previews were not
restarted. The focused quiz test first verifies served JavaScript matches source.

```sh
(cd Beasts_Flask && PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B -m pytest -p no:cacheprovider tests/test_preparedness.py tests/test_auth.py -q --disable-warnings)
```

Actual: **49 passed, 2521 warnings in 6.52s**, exit 0. Warnings are existing
SQLAlchemy/datetime deprecations, not failed assertions. This includes all 1,024
boolean combinations within one test, not 1,024 separate test cases.

```sh
(cd Beasts_Flask && PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B -m pytest -p no:cacheprovider tests/test_preparedness.py -k 'quiz' -q --disable-warnings)
```

Actual focused confirmation: **15 passed, 26 deselected, 759 warnings in 1.77s**,
exit 0. These cases overlap the 49-test run; counts must not be summed.

```sh
PYTHONDONTWRITEBYTECODE=1 Beasts_Flask/.venv/bin/python -B Beasts_FrontEnd/scripts/test-request-worker.py
```

Actual: **12 passed, 0 failed**, exit 0; controlled-transport Chromium cases.
These simulate transport responses and are separate from real API tests.

```sh
PYTHONDONTWRITEBYTECODE=1 PNEC_PREVIEW_URL=http://127.0.0.1:4600 Beasts_Flask/.venv/bin/python -B Beasts_FrontEnd/scripts/test-quiz.py
```

Actual: exit 0, with these checks passing:

- Served quiz and request JavaScript match current source.
- 0/10: HTTP 200, score 0, ordered kit/water/food tips, `Saved.`, SQLite values,
  and all answers/result restored on reload.
- 5/10 (first five True): HTTP 200, score 50, ordered meeting/contacts/alerts tips,
  `Saved.`, SQLite values, and all answers/result restored on reload.
- 10/10: HTTP 200, score 100, empty recommendations, review/practice guidance,
  `Saved.`, SQLite values, and all answers/result restored on reload.
- An intercepted outgoing POST was deliberately replaced with `answers: {}`;
  the real disposable Flask server returned HTTP 400. The UI showed
  `Answer all ten questions with yes or no.`; the previously saved all-true answers
  remained unchanged in SQLite and the 100% result survived reload. This is
  controlled invalid input, not a simulated server response or production event.

```sh
PYTHONDONTWRITEBYTECODE=1 PNEC_PREVIEW_URL=http://127.0.0.1:4600 Beasts_Flask/.venv/bin/python -B Beasts_FrontEnd/scripts/test-profile.py
PYTHONDONTWRITEBYTECODE=1 PNEC_PREVIEW_URL=http://127.0.0.1:4600 Beasts_Flask/.venv/bin/python -B Beasts_FrontEnd/scripts/test-account-regression.py
```

Both exited 0. Profile flow passed registration, cookie/bearer login/logout,
edit/cancel/validation, direct database checks, reload, new-email login, database
persistence across Flask restart, calendar and eight profile navigation links,
ownership and protected profile. Account regression reported seven passing groups:
pending-session login handling; profile-load retry; unavailable-neighborhood
preservation; avatar validation/persistence; failed-logout retry; captured-mail
reset; and responsive login/profile checks at 320/390/768/1280px. These are
scenario groups, not additional pytest totals. Admin-seed warnings were expected
for synthetic databases without an admin password; the account suite also logged
an unavailable-risk warning. Neither suite failed.

Additional executed assertions (repository root):

```sh
PYTHONDONTWRITEBYTECODE=1 Beasts_Flask/.venv/bin/python -B - <<'PY'
import sys
sys.path.insert(0, 'Beasts_Flask')
from app.services.preparedness_service import QUIZ, evaluate_preparedness, assessment
for count in [0, 5, 10]:
    answers = {key: i < count for i, (key, _, _) in enumerate(QUIZ)}
    expected = {'score': count * 10, 'recommendations': [q[2] for q in QUIZ[count:]][:3]}
    assert assessment(answers) == expected
for limit in [0, 1, 3, 20]:
    result = evaluate_preparedness({}, QUIZ, limit)
    assert result == {'score': 0, 'recommendations': [q[2] for q in QUIZ][:limit]}
PY
```

The executed equivalent printed PASS for all seven fixture/limit checks:
0/50/100 scores and recommendation counts 0/1/3/10 for limits 0/1/3/20.

`git diff --check`: exit 0, no whitespace errors. The final preservation check
compares SHA-256 hashes against a baseline of all 4,355 tracked/nonignored files
captured before edits; only this issue's explicitly listed files may differ.

## Files added or changed by this follow-up

- Added `Beasts_FrontEnd/scripts/test-quiz.py` (focused isolated browser regression).
- Added this follow-up report.
- Added `ISSUE-29-ALGORITHM-REVIEW.md` (attributed study aid).
- Added `ISSUE-29-TRACING-PRACTICE.md` (blank before/after worksheet).
- Appended a pointer in the existing `REPORT.md`; retained its historical text.

No existing application, test, screenshot, Kanban or teammate file was replaced.
No commits, pushes, PRs, merges, deployments, issue edits or status changes.
New files/evidence are local and unpublished; no new GitHub URLs are claimed.
Open-Coding-Society/pages and PR #1917 were not modified.

## Personal review still required

Samanvi must complete the worksheet herself, provide her own explanation and
reflection tied to parent #28, identify her actual contribution versus inherited
and AI-assisted work, record authentic review feedback, and explicitly approve
closure. Published engineering evidence and these automated passes cannot fulfill
those personal acceptance criteria. This follow-up does not claim public
deployment parity, new screenshots, measured learning, or Create eligibility.
