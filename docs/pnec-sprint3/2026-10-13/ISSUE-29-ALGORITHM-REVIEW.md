# Issue #29: algorithm review aid

Prepared October 28, 2026 with OpenAI Codex assistance. This explanation is a
study aid for Samanvi to review; it is not her personal explanation, measured
learning, reflection, or independently prepared Create artifact.

## What is already implemented

[The service](../../../Beasts_Flask/app/services/preparedness_service.py) defines
`evaluate_preparedness(answers, questions, recommendation_limit=3)`. It counts
ready answers, calculates a percentage, and returns the earliest missing-action
recommendations in question order. The October 13 implementation and tests were
already published in commit `b8bae2149da8b2ca87f9a2ac5cbb3191198e0759`;
this review does not claim a new student-authored algorithm.

| Parameter | Meaning | Effect |
| --- | --- | --- |
| `answers` | Dictionary mapping question IDs to answers | Only the exact value `True` increases the ready count. |
| `questions` | Ordered list of `(ID, question text, tip)` tuples | Determines the processed IDs, denominator, and recommendation order. |
| `recommendation_limit` | Intended nonnegative integer maximum, default 3 | Caps the returned tips without stopping the scoring loop. The public quiz API does not accept this parameter. |

The helper assumes dictionary/list inputs from its callers; it is not the API
validator. Direct missing answers count as not ready and unrelated keys are
ignored. In contrast, the API rejects incomplete, extra-key, or nonboolean answer
sets before saving. Do not change this boundary just to make the helper validate
all possible Python inputs.

## Walk through the procedure

1. Initialize `ready = 0` and an empty `recommendations` list.
2. Visit every tuple in `questions` once with `for key, _, tip in questions`.
   `_` receives the question text, which scoring does not need. The loop has no
   explicit index variable; the worksheet's index labels identify each visit.
3. If `answers.get(key) is True`, increment `ready`.
4. Otherwise, if the recommendation list is shorter than the limit, append the
   current tip. Once the list is full, keep visiting questions to count later
   ready answers correctly.
5. Calculate `round(ready / len(questions) * 100)`. For an empty question list,
   select score 0 instead of dividing by zero.
6. Return `{'score': score, 'recommendations': recommendations}`. No answers are
   saved by this function itself.

This is sequencing (initialization, traversal, calculation, return), selection
(`if` / `elif` and the empty-list condition), and bounded iteration (one visit
per question). The question list avoids copying a separate scoring branch for
each question. The recommendations list collects a variable number of actions.
For `n` questions and a nonnegative integer limit `L`, time is O(n) and additional
recommendation storage is O(min(n, L)); reaching the limit does not end the loop.

## Actual callers and persistence

- `assessment(answers)` calls `evaluate_preparedness(answers, QUIZ)` with limit 3.
- [Quiz API](../../../Beasts_Flask/app/routes/preparedness.py): GET
  `/api/preparedness/quiz` returns the ten questions. Authenticated POST requires
  exactly their ten IDs and boolean values, saves `row.quiz_answers`, commits,
  and calls `assessment(answers)` for the response. Invalid answer sets return
  HTTP 400 with `Answer all ten questions with yes or no.`; missing authentication
  returns 401.
- `household_dict(row)` calls `assessment(row.quiz_answers)` when saved answers
  exist. Authenticated GET `/api/preparedness` therefore restores answers and
  the assessment after refresh. No saved answers yields `assessment: null`.
- [Database model](../../../Beasts_Flask/app/models/operations.py):
  `HouseholdPreparedness.quiz_answers` is JSON keyed to the user's account.
- [Browser caller](../../../Beasts_FrontEnd/assets/js/pages/community-tools.js):
  `quiz(parent)` loads questions and saved answers, converts Yes/No into booleans,
  and submits through
  [the existing request worker](../../../Beasts_FrontEnd/assets/js/api/preparedness-api.js).
  It renders the returned score and tips; an empty tips list shows review/practice
  guidance. Generic form handling displays `Saved.` or the request error.
- [Feature page](../../../Beasts_FrontEnd/pages/checklist.html) includes the quiz
  through the existing community tools; no second survey is necessary.

## How to review personally

Complete the before round of the [blank worksheet](ISSUE-29-TRACING-PRACTICE.md)
before reading the existing [executed verification traces](QUIZ-TRACES.md).
Then read the procedure and this aid, explain it aloud in your own words, and
complete the after round without copying the verification tables. Record actual
errors and elapsed times, even if performance stays the same or gets worse.

Questions to answer yourself: Why must scoring continue after three tips? Why
does `1` not satisfy `is True`? What changes if question order or the limit changes?
Why can a direct helper call tolerate missing answers while the API rejects them?
Where does persistence happen? Your answers and review approval remain pending.
