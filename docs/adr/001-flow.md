# ADR-01. Prioritise coverage, then balance equal-length duties

**Status** Accepted for the PoC. FR-02 to FR-04 and NFR-01/03/05.

A single early choice can consume the only afternoon volunteer. Greedy is
simple and fast, but cannot recover that choice. Full enumeration supplies
an independent check for tiny cases only. A general integer model would
express preferences, but adds a solver dependency for an equal-block problem.

Use a minimum-cost maximum flow with a unit-capacity volunteer-day edge,
eligibility edges to blocks and demand capacities at the sink. Parallel unit
arcs into each volunteer with costs 1,3,...,2k-1 give a load of k total cost
k squared. For any fixed number of assignments and volunteers this also
minimises the variance of weekly counts. This objective cannot capture
personal preferences or unequal shift lengths.

Repeatedly choose a shortest augmenting path in the residual graph. Reverse
arcs permit a previous choice to change. Bellman-Ford handles negative reverse
costs. Each step adds one position. Stop when no augmenting path remains.
See J. Erickson, Minimum-Cost Flows, sec. G.2, 2022,
https://courses.grainger.illinois.edu/cs473/fa2022/notes/G-mincostflow.pdf

Revisit if AT-10 fails or unequal durations, certifications or consecutive-day
rules become mandatory. Preserve the fixtures as a regression suite.
