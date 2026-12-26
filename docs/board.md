# Task board and prioritised backlog

S1 is the individual student owner for analysis, code, checks and release.
All planning hours are estimates. The entries below describe deliverables,
not independent authorship. AI assistance is documented in ai-log.md.

## Available for review

Commit IDs refer to the preparation history in `history/ShiftFair.bundle`.

| Card | Evidence | Commit | Owner |
|---|---|---|---|
| P01 | Protocol and generated fixtures | 12dc828 | S1 |
| P02 | Planner, control, CLI, audit | 5d85db0 | S1 |
| P03 | Oracle, regression and benchmark | 8a59839 | S1 |
| P04 | Recorded local run and exports | 7d8d278 | S1 |
| P05 | Four SVG and PNG views | 33ad8e0 | S1 |

## Remaining cards in execution order

Must work takes precedence when capacity is constrained. Only one task is in
progress at once. B01 is ready now. Move a card to Done after a matching test
or review record and an evidence link. Other cards require the listed
dependencies. B09 additionally requires consent. B10 consumes pilot observations
when available. B11 includes all delivered Should items.

| Card | Priority | Week | Hours | Depends on | Task | Exit check | Requirement | Owner | State |
|---|---|---|---|---|---|---|---|---|---|
| B01 | M | 5 | 6 | PA2 | Improve input errors | Point to the day and field in 12 invalid fixtures. | FR-01 | S1 | Ready |
| B02 | M | 5 | 4 | B01 | Extend rule tests | Recheck the oracle and 16-person cap boundaries. | FR-02 to FR-04, NFR-01 | S1 | Planned |
| B03 | S | 6 | 6 | B01 | Add CSV import | Pass AT-13 with a sample template. | FR-08 | S1 | Planned |
| B04 | M | 6 | 4 | B02 | Check gap reports | Reconcile all 14 rows for empty and short weeks. | FR-05 | S1 | Planned |
| B05 | S | 7 | 6 | B04 | Add a staffing scenario | Pass AT-14 for 7, 8 and 16 people. | FR-09 | S1 | Planned |
| B06 | M | 7 | 4 | B04 | Harden file export | Simulate disk failure. Remove partial output. | FR-06 | S1 | Planned |
| B07 | M | 8 | 6 | B02, B06 | Repeat the benchmark | Archive a clean run and a separate stress run. | FR-07, NFR-02/03/05 | S1 | Planned |
| B08 | M | 8 | 4 | B04 | Write a one-page guide | Rehearse the task. Confirm pilot permission. | NFR-04 | S1 | Planned |
| B09 | S | 9 | 6 | B08 | Run the usability check | Log aggregate AT-11 or state why it is unverified. | NFR-04 | S1 | Planned |
| B10 | M | 9 | 4 | B07 | Fix release blockers | Retest failures. Document optional deferrals. | All Must | S1 | Planned |
| B11 | M | 10 | 6 | B10 | Run release regression | Verify all Must tests from a fresh clone. | All Must | S1 | Planned |
| B12 | M | 10 | 4 | B11 | Prepare the handover | Check exports, review access and rehearse the demo. | All Must | S1 | Planned |
