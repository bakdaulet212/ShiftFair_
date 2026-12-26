# Risk register for weeks 5-10

S1 owns all responses and reviews risks at the weekly checkpoint. These are
planning judgements per event over the remaining period, not historical rates.
High impact blocks release, risks disclosure or threatens recovery. Medium
requires replanning. Low can be absorbed locally. Probability is low below
20%, medium at 20-39% and high at 40% or above. Exposure uses the chance of
one occurrence multiplied by its conditional cost. A labour hour is valued at
KZT 2,000 solely for planning. Direct amounts are hypothetical allowances.

| Risk | Event | Severity | Probability | Hours | Direct KZT | Impact KZT | EMV KZT | Owner | Trigger and response |
|---|---|---|---|---|---|---|---|---|---|
| R-01 | A rule error permits two daily duties. | H | 15% | 8 | 0 | 16000 | 2400 | S1 | A failed audit blocks export. Add the failing case and rerun the oracle. |
| R-02 | Scarce availability leaves gaps. | M | 40% | 3 | 0 | 6000 | 2400 | S1 | Any SHORT result triggers a block review. Seek extra availability and rerun without relaxing caps. |
| R-03 | Slow cases delay the demo. | M | 20% | 5 | 0 | 10000 | 2000 | S1 | At p95 above 500 ms, profile the solver. Keep the 16-person limit and repeat all rounds. |
| R-04 | Recruitment or consent fails. | M | 30% | 4 | 0 | 8000 | 2400 | S1 | If fewer than five opt in by W8, use a walkthrough for defects. Keep AT-11 unverified. |
| R-05 | A linked roster exposes identities. | H | 10% | 10 | 0 | 20000 | 2000 | S1 | Use synthetic IDs. On a real-data import, stop sharing, isolate the file and escalate to the supervisor. |
| R-06 | Hardware failure forces paid recovery. | H | 10% | 5 | 15000 | 25000 | 2500 | S1 | Verify the bundle in W7. On failure, use a lab PC and seek approval before buying recovery media. |
| R-07 | Pilot printing or travel exceeds budget. | L | 25% | 1 | 6000 | 8000 | 2000 | S1 | If a quote exceeds KZT 5,000, use digital guides and a campus room. Avoid unapproved spending. |
| R-08 | Optional features delay release. | M | 30% | 6 | 0 | 12000 | 3600 | S1 | If a week exceeds 12 h, drop B05 first, then B03. Protect B07 and B11. |

Expected labour = 8.15 h. Expected direct outlay = KZT 3,000.
Total expected exposure = KZT 19,300. The 12 h reserve covers
the expected labour component, not simultaneous worst cases. No paid service
is necessary. Spending over KZT 5,000 requires a budget decision. Use the lab
and a digital guide first. Review any high-impact event immediately.
