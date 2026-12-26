# Supervisor review record

Status at pa2: no comments or approvals supplied. No review meeting claimed.

| Topic for review | Current proposal | Decision | Next action |
|---|---|---|---|
| Domestic rules | Use synthetic cases only. Review Law No. 94-V, arts. 7, 11, 12 and any campus requirements. | Pending | S1 to verify applicability and storage before real data. |
| Volunteer participation | Review Law No. 42-VI, Art. 12(3), subparagraphs 1 and 2 (report §9, ref. [5]). | Pending | S1 to confirm applicability and the organiser's withdrawal procedure with the supervisor. |
| Pilot | Five consenting coordinators using synthetic fixtures. | Pending | S1 to confirm protocol by W8 or keep AT-11 open. |
| Scope and calendar | Equal two-hour blocks, weeks 1-10. | Pending | S1 to verify milestones against the course calendar. |

When actual feedback arrives, record its date, exact comment, affected
requirement, response, evidence commit and remaining issue in a new commit.
Preserve the submitted pa2 tag.

## Source check after `pa2` — volunteer participation

[Kazakhstan Law No. 42-VI of 30 December 2016, On Volunteer Activity](https://adilet.zan.kz/rus/docs/Z1600000042),
[Article 12, paragraph 3](https://old.adilet.zan.kz/rus/docs/Z1600000042#z46),
gives volunteers the right to choose whether to participate, subject to
applicable law (subparagraph 1), and to stop volunteering (subparagraph 2).
If a volunteer has signed a civil-law contract, its terms govern withdrawal.

**Proposed ShiftFair procedure (FR-02).** The coordinator confirms proposed
shifts with volunteers. If availability changes, the coordinator updates
the input and reruns the planner. These steps are design choices.

**Acceptance check (AT-02).** In a copy of `examples/monday.json`, change
V01 from `B------` to `M------`. Both volunteers are now available only
in the morning. The audit must reject the old afternoon assignment, and
the new roster must report one open afternoon position.
