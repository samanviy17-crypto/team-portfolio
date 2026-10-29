# Issue #29: personal timed tracing worksheet

Prepared with OpenAI Codex assistance on October 28, 2026. All student answers,
elapsed times, error counts, and reflections below are intentionally blank.
This is an uncompleted practice worksheet, not evidence of student work.

## Instructions

Use `evaluate_preparedness(answers, QUIZ, 3)` from
[the service](../../../Beasts_Flask/app/services/preparedness_service.py).
Keep the published answer tables closed during each timed round. Suggested
budget: four minutes per fixture, twelve minutes per round; record actual elapsed
time and continue if needed. Do not treat the suggested budget as a measured time.

Round 1 is before studying the review aid. After the round, compare against the
existing [agent verification traces](QUIZ-TRACES.md), marking errors honestly.
Study the source and [review aid](ISSUE-29-ALGORITHM-REVIEW.md), then attempt round
2 unaided. If you already studied the solutions, disclose that in your reflection;
do not label an assisted attempt as an unaided baseline.

Fixture inputs, in question order:

- A: all ten answers are `False`.
- B: `kit`, `water`, `food`, `medications`, `route` are `True`; the other five are `False`.
- C: all ten answers are `True`.

For each row record which branch runs, cumulative ready count, cumulative
percentage (`ready / 10 * 100`), and recommendation IDs in order. The code stores
tip text, but IDs may be used as shorthand while tracing. It computes the actual
percentage only after the loop; the running percentage column is a practice aid.
Count each incorrect trace/output cell as one error; count unanswered required
cells separately. Use the same counting rule in both rounds. Do not count blank
optional reflection space as an algorithm error.

## Round 1: before study

Date: __________  Assistance/solution exposure: __________

### Fixture A — all false

Start time: __________  Finish time: __________  Actual elapsed: __________

| Index | Question ID | Answer | Branch | Ready count | Running % | Recommendations so far |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | kit | | | | | |
| 1 | water | | | | | |
| 2 | food | | | | | |
| 3 | medications | | | | | |
| 4 | route | | | | | |
| 5 | meeting | | | | | |
| 6 | contacts | | | | | |
| 7 | alerts | | | | | |
| 8 | pets | | | | | |
| 9 | practice | | | | | |

Predicted final output (score and ordered tip text):

________________________________________________________________________

Verified actual output (fill only after stopping the timer):

________________________________________________________________________

Incorrect cells: __________  Unanswered required cells: __________

Corrections and reason for each mistake: __________________________________

### Fixture B — mixed

Start time: __________  Finish time: __________  Actual elapsed: __________

| Index | Question ID | Answer | Branch | Ready count | Running % | Recommendations so far |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | kit | | | | | |
| 1 | water | | | | | |
| 2 | food | | | | | |
| 3 | medications | | | | | |
| 4 | route | | | | | |
| 5 | meeting | | | | | |
| 6 | contacts | | | | | |
| 7 | alerts | | | | | |
| 8 | pets | | | | | |
| 9 | practice | | | | | |

Predicted final output (score and ordered tip text):

________________________________________________________________________

Verified actual output (fill only after stopping the timer):

________________________________________________________________________

Incorrect cells: __________  Unanswered required cells: __________

Corrections and reason for each mistake: __________________________________

### Fixture C — all true

Start time: __________  Finish time: __________  Actual elapsed: __________

| Index | Question ID | Answer | Branch | Ready count | Running % | Recommendations so far |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | kit | | | | | |
| 1 | water | | | | | |
| 2 | food | | | | | |
| 3 | medications | | | | | |
| 4 | route | | | | | |
| 5 | meeting | | | | | |
| 6 | contacts | | | | | |
| 7 | alerts | | | | | |
| 8 | pets | | | | | |
| 9 | practice | | | | | |

Predicted final output (score and ordered tip text):

________________________________________________________________________

Verified actual output (fill only after stopping the timer):

________________________________________________________________________

Incorrect cells: __________  Unanswered required cells: __________

Corrections and reason for each mistake: __________________________________

## Round 2: after study

Date: __________  Assistance/solution exposure: __________

### Fixture A — all false

Start time: __________  Finish time: __________  Actual elapsed: __________

| Index | Question ID | Answer | Branch | Ready count | Running % | Recommendations so far |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | kit | | | | | |
| 1 | water | | | | | |
| 2 | food | | | | | |
| 3 | medications | | | | | |
| 4 | route | | | | | |
| 5 | meeting | | | | | |
| 6 | contacts | | | | | |
| 7 | alerts | | | | | |
| 8 | pets | | | | | |
| 9 | practice | | | | | |

Predicted final output (score and ordered tip text):

________________________________________________________________________

Verified actual output (fill only after stopping the timer):

________________________________________________________________________

Incorrect cells: __________  Unanswered required cells: __________

Corrections and reason for each mistake: __________________________________

### Fixture B — mixed

Start time: __________  Finish time: __________  Actual elapsed: __________

| Index | Question ID | Answer | Branch | Ready count | Running % | Recommendations so far |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | kit | | | | | |
| 1 | water | | | | | |
| 2 | food | | | | | |
| 3 | medications | | | | | |
| 4 | route | | | | | |
| 5 | meeting | | | | | |
| 6 | contacts | | | | | |
| 7 | alerts | | | | | |
| 8 | pets | | | | | |
| 9 | practice | | | | | |

Predicted final output (score and ordered tip text):

________________________________________________________________________

Verified actual output (fill only after stopping the timer):

________________________________________________________________________

Incorrect cells: __________  Unanswered required cells: __________

Corrections and reason for each mistake: __________________________________

### Fixture C — all true

Start time: __________  Finish time: __________  Actual elapsed: __________

| Index | Question ID | Answer | Branch | Ready count | Running % | Recommendations so far |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | kit | | | | | |
| 1 | water | | | | | |
| 2 | food | | | | | |
| 3 | medications | | | | | |
| 4 | route | | | | | |
| 5 | meeting | | | | | |
| 6 | contacts | | | | | |
| 7 | alerts | | | | | |
| 8 | pets | | | | | |
| 9 | practice | | | | | |

Predicted final output (score and ordered tip text):

________________________________________________________________________

Verified actual output (fill only after stopping the timer):

________________________________________________________________________

Incorrect cells: __________  Unanswered required cells: __________

Corrections and reason for each mistake: __________________________________

## Explain and vary the algorithm yourself

Your own explanation of purpose, parameters, list, loop and selection:

________________________________________________________________________

________________________________________________________________________

Predict what changes with limits 0, 1 and a limit larger than the question count:

________________________________________________________________________

Why must scoring continue after the recommendation limit is reached?

________________________________________________________________________

Predict empty-question output and explain how division by zero is avoided:

________________________________________________________________________

Describe missing answers and unknown keys for the helper versus the API:

________________________________________________________________________

Explain where answers are saved and how the page restores them:

________________________________________________________________________

## Compare actual rounds and reflect

| Fixture | Before elapsed | After elapsed | Before errors / blanks | After errors / blanks | Observed change |
| --- | --- | --- | --- | --- | --- |
| A | | | | | |
| B | | | | | |
| C | | | | | |

What did you observe, without assuming improvement?

________________________________________________________________________

Which loop/selection mistake did you make or learn to check?

________________________________________________________________________

How does this connect to your actual Big Idea 3 weakness in parent issue #28?

________________________________________________________________________

Which parts did you personally contribute, and which were inherited or AI-assisted?

________________________________________________________________________

Reviewer and actual feedback: ____________________________________________

Your review/understanding confirmation and date: ___________________________

Your explicit approval to close issue #29 (leave blank until ready): __________
