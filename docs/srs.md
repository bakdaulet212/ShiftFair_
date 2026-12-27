# Software requirements specification v1.1

The coordinator must fill a week of equal-length event duties without double
booking. Volunteers provide availability outside the program. One position is
one person's duty in one two-hour block. M means 10:00-12:00, A means
15:00-17:00, B means either and - means unavailable. At most one block is
allowed per day. The same cap (1 to 7) applies to every volunteer. Accept
1 to 16 distinct IDs V01-V99. Monday through Sunday each have [M,A] demands
from 0 to 16 per block. No extra fields, repeated keys or real identifiers.
A shortage is a valid result. Role skills, shift swaps, payroll, split shifts
and cross-week preferences are outside this model.

Coverage F is the count of assignments. With balanced two-hour blocks, compare
Q = sum of squared weekly counts only at the same F for the same people.
A complete roster has zero gaps. AT-01 to AT-10 and AT-12 have local evidence.
AT-11, AT-13 and AT-14 are planned. M means Must and S means Should. All
requirements originate in this proposed case. None implies stakeholder sign-off.

| ID | Priority | Obligation | Acceptance test | Component | Follow-up |
|---|---|---|---|---|---|
| FR-01 | M | Validate a weekly JSON request. | AT-01. Accept the full fixture. Reject duplicate IDs, bad codes or cap 0 before export. | planner.parse | B01 |
| FR-02 | M | Enforce availability, one block per day and the weekly cap. | AT-02. Reject a double booking, wrong block, excess demand or a sixth duty at cap 5. | audit.inspect | B02 |
| FR-03 | M | Maximise filled positions without overbooking. | AT-03. Fill both Monday positions and exactly 35 of 38 with seven people at cap 5. | planner.optimise | B02 |
| FR-04 | M | Minimise squared loads at maximum coverage. | AT-04. With eight available people, fill 38 with six loads of 5, two of 4 and Q = 182. | planner.Network | B02 |
| FR-05 | M | Identify all unfilled positions by day and block. | AT-05. Show SHORT and three openings for seven people. Show COMPLETE only at zero gaps. | audit.inspect | B04 |
| FR-06 | M | Export a CSV roster and JSON summary to a fresh folder. | AT-06. Reconcile all 14 rows. Reject an existing folder and leave its contents intact. | shiftfair.export | B06 |
| FR-07 | M | Offer the greedy policy for comparison. | AT-07. The baseline flag fills 1 of 2 on Monday. Default mode fills both. | planner.greedy | B07 |
| FR-08 | S | Import availability from CSV. | AT-13. Equivalent CSV and JSON give identical rosters. Reject a duplicate CSV ID. | Planned importer | B03 |
| FR-09 | S | Show the benefit of adding one fully available volunteer. | AT-14. From the seven-person case, report a gain of 3 and keep the original unchanged. | Planned scenario runner | B05 |
| NFR-01 | M | Match the exact optimum on small inputs. | AT-08. Match both coverage and Q on 256 of 256 exhaustive cases. | audit.oracle | B02 |
| NFR-02 | M | Return repeatable allocations. | AT-09. Reversing input order changes no row. All 60 weeks repeat exactly over three runs. | planner.optimise | B07 |
| NFR-03 | M | Keep solver p95 at or below 500 ms per weekly case. | AT-10. Meet the threshold in each of three rounds using the protocol on page 6. | evaluate.evaluate | B07 |
| NFR-04 | S | Make a shortfall easy to locate. | AT-11. At least 4 of 5 new coordinators find the count and a short block unaided in 180 s. | Guide and CLI | B09 |
| NFR-05 | M | Improve on greedy coverage without worsening a tie. | AT-12. Win at least one of 60 weeks, lose none and never increase Q at equal coverage. | evaluate.evaluate | B07 |

AT-01 through AT-09 map to tests/test_planner.py. AT-09, AT-10 and AT-12
also use evaluate.py and evidence/run/. See protocol.md for conditions. For
AT-13 use columns id,Mon,Tue,Wed,Thu,Fri,Sat,Sun with the same four codes.
AT-14 expects a 0 gain for a full roster and a clear limit warning for a
17th person. Do not modify the baseline file. Changes require a corresponding
test update, an affected component review and a fresh result directory.

## Week 5 acceptance addendum

- B01 extends AT-01. For day-specific errors, identify the demand day and
  block or the availability ID and day. For structural errors, identify the
  offending field. Verify 12 CLI rejections and no export. See
  [invalid.csv](../evidence/mtr/demo/invalid.csv).
- B02 extends AT-02, AT-03, AT-04 and AT-08. Check 16 volunteers for cap 1
  through 7, mixed eligibility, and rejection of volunteer 17. Repeat the
  exhaustive two-day check with cap 1 in addition to cap 2. See
  [test_mtr.py](../tests/test_mtr.py) and [MTR checks](../evidence/mtr/scenarios.txt).
- AT-11, AT-13 and AT-14 remain open. The four offline HTML examples are a
  demonstration of the two policies. Python remains the reference for file
  ingestion and validation. No project requirement was removed.
