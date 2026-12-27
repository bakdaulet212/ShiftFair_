# Architecture description

The entity is a one-week event planner. The operator supplies one JSON file,
reviews a result and decides whether to distribute it. Diagrams live in
../diagrams/ as editable SVG text and shape elements with adjacent PNG exports.

| View | Concern and notation | Interpretation, design choice and code |
|---|---|---|
| V1 context | Coordinator, volunteer confidentiality. A dashed handoff is outside the application. | Volunteers provide coded availability to the coordinator. One local process prints status and can create two local files. Direct volunteer accounts would expand the boundary. See shiftfair.main and ADR-02. |
| V2 use cases | Operator control. Solid associations, mandatory include and optional extend. | Every valid planning request passes validation and audit. The operator can select a comparison policy before solving and request export after checking. Automatic publication would bypass review. See shiftfair.main, planner.parse, audit.inspect. |
| V3 components | Maintainer, rule isolation. Arrows denote calls. | The CLI sends one case to one policy and audits returned assignments before calling export. Separate validation avoids relying on a solver's own totals. A single routine would make independent tests harder. See planner.py, audit.py and shiftfair.py. |
| V4 optimisation | Reviewer, feasible allocation. Directed arcs, capacity / unit cost. | The Monday network has a flexible and a morning-only volunteer. The dashed link remains unused. Greedy loses the afternoon. See planner.Network, optimise and ADR-01. |

## Correspondence checks
V1's sole software user is V2's actor. FR-07 selects one V3 policy. The
default constructs V4. Exactly one V3 audit checks either policy. V1 files
are the FR-06 outputs. An invalid request stops before the solver. No real
volunteer record, remote service, persistent server or relational schema
is needed. Each assignment refers to one ID and one (day, block). A block
contains its need, assigned IDs and gap. The per-ID load equals the count
of that ID across all blocks. AT-02, AT-05 and AT-06 check these relationships.

## Standards applicability
Use ISO/IEC/IEEE 29148:2018 to structure obligations and verification links
(FR-02, FR-05 and NFR-03 in srs.md). Use ISO/IEC/IEEE 42010:2022 to separate
operator, maintainer and reviewer concerns and connect views to rationale.
This is a tailored application, with no claim of full conformance.
https://www.iso.org/standard/72089.html
https://www.iso.org/standard/74393.html

Kazakhstan Law No. 94-V, On Personal Data and their Protection, arts. 7,
11 and 12, is relevant if codes can identify a person. Synthetic inputs only.
Review lawful collection, consent or a permitted exception, confidentiality,
minimum fields, retention and storage within Kazakhstan before a real pilot.
See supervisor-feedback.md. https://adilet.zan.kz/eng/docs/Z1300000094

## MTR demo path

The Python command, export and independent audit remain the reference path.
The notebook contains copies of the current Python sources and tests. The
offline HTML file offers four synthetic inputs and a weekly cap. Its local
JavaScript implementation returns the same result structure as Python.
`check_demo.js` checks both policies on the four presets with all seven caps
and the 60 seeded weeks. This checks assignment parity, not browser rendering.
No volunteer record leaves the device when the local demo runs.
