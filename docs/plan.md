# Weekly project plan and estimates

The planning assumption is a 10-week trimester. Weeks 1-4 describe a work
breakdown for PA2, not a retrospective timesheet. The reference point is the
week 4 design review. Confirm dates and any course-specific changes in Moodle.
The solo student S1 owns every task. A supervisor may advise on the pilot and
domestic requirements. Neither approval nor a scheduled meeting is assumed.

| Week | Milestone | Reviewable result | Predecessor | Estimated h |
|---|---|---|---|---|
| 1 | Scope | Define the coordinator, two blocks and the daily limit. | None | 4 |
| 2 | Requirements | Specify input rules, coverage and worked cases. | Scope | 6 |
| 3 | Design | Choose the network and freeze the comparison. | Cases | 8 |
| 4 | PA2 review | Run the prototype, check diagrams and prepare tag pa2. | Design | 10 |
| 5 | Sprint 1 | B01 + B02. Accept valid requests and reject bad assignments. | PA2 | 10 |
| 6 | Sprint 1 | B03 + B04. Review import parity and accurate gap reports. | W5 | 10 |
| 7 | Sprint 2 | B05 + B06. Test staffing changes and interrupted exports. | B04 | 10 |
| 8 | Sprint 2 | B07 + B08. Freeze measured results and the pilot guide. | B06, B04 | 10 |
| 9 | Sprint 3 | B09 + B10. Record pilot status and close blocking defects. | B07, B08 | 10 |
| 10 | Sprint 3 | B11 + B12. Reproduce the release and deliver the review. | B10 | 10 |

Weeks 1-4 total 28 estimated hours. Each of three two-week sprints has
24 available hours. Allocate 20 and reserve 4. The remaining estimates total
60 h and reserves total 12 h. The whole course estimate is 88 h before
reserve. Each six-hour card allows 1 h design, 3 h execution and 2 h review.
Each four-hour card allows 1 h setup, 2 h execution and 1 h verification.
See board.md for acceptance checks, order and dependencies. Track hours
weekly. When a week projects over 12 h, defer B05, then B03. Do not cut the
independent checks. If a blocker survives W10, report a limited prototype.
Critical chain: B01 -> B02 -> B04 -> B06 -> B07 -> B10 -> B11 -> B12.

## MTR checkpoint at the end of week 5

The post-PA2 baseline totals 60 estimated hours. B01 (6 h) and B02 (4 h)
passed, leaving 50 h. Throughput to date is two cards this week, worth 10
estimated hours. Sprint 1 ends in week 6, so final sprint velocity is pending.
The weekly burndown records only the start and review snapshots.
[Chart](../evidence/mtr/burndown.png) and [data](../evidence/mtr/burndown.csv).

Using the PA2 planning rate of KZT 2,000 per estimated hour gives PV and EV
of KZT 20,000 for week 5, SV of KZT 0 and SPI of 1.00. This measures completion
against the checkpoint. Actual hours and expenses were not logged. AC, CV
and CPI are unavailable. CV = EV - AC. If hours H and direct costs D become
available, use CV = 20,000 - (2,000 × H + D) in KZT. Keep estimates separate
from time spent. Start recording actuals in [the weekly log](actuals.csv).
No scope cuts were made. The HTML demonstration is a review aid and earns
no extra planned hours.
