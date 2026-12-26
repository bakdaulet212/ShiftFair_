# ShiftFair evaluation protocol v1

## Question and frozen design
Can a weekly planner fill positions a chronological greedy rule misses without
compromising eligibility, the one-block daily rule or the weekly cap? At equal
coverage, can it reduce the sum of squared volunteer loads? This file and the
case generator are versioned before measurement. The unit of analysis is one
synthetic seven-day event, not a person. No personal data, observed outcomes
or user interviews are assumed.

## Input and policies
* Two equal two-hour blocks per day, M then A, Monday to Sunday. Demand is
  (3,2) on days 1-4 and (4,2) on days 5-7, for 38 positions.
* Three named cases: 8 fully available volunteers capped at 5, 7 fully
  available at 5 and a two-person Monday with one flexible and one M-only
  volunteer for one M and one A position. The first case has a theoretical
  lower bound of 6 x 25 + 2 x 16 = 182 load points at coverage 38.
* 60 paired event cases. For each seed 0..59 use Python random.Random(seed)
  and 8 + seed % 3 volunteers at cap 5. For each volunteer in ID order and
  each weekday in chronological order use one random() draw. Set '-' below
  0.10, M below 0.30, A below 0.50 and B otherwise. Save all input cases.
* B0 fills each position in time order, taking the eligible unused volunteer
  with the fewest assignments so far, then smallest ID. No backtracking.
* B1 uses minimum-cost maximum flow. Cover as many positions as possible
  first, then minimise Q = sum of squared assignment counts. Identical inputs,
  caps, availability, ordering and independent validation for both solvers.
* Independently enumerate all 4^4 = 256 two-volunteer, two-day availability
  matrices at cap 2 and demand (1,1) on each of those days. All other days
  are empty. Check both objective values by exhaustive assignment search.

## Measurement and thresholds
1. Validate every output independently. Require zero hard-rule violations and
   256/256 oracle matches. Require 38 filled, Q = 182 in the full case, 35
   filled and exactly three gaps in the seven-person case, and 2 vs 1 on Monday.
2. For each pair record filled positions, gaps, Q, maximum minus minimum load,
   and run time. Require B1 to cover at least as many positions in every pair,
   strictly more in at least one pair and no greater Q on every coverage tie.
   Report wins, ties, losses, total coverage / 2,280, and Q on ties only.
   Do not compare Q across unequal totals or generalise to real events.
3. Single-process CPython, local files, no network. Warm up each solver once on
   the full case. Run each of the 60 inputs once per solver per round for three
   rounds, alternating first solver by seed plus round parity. Time only the
   solver with perf_counter_ns. Record every observation. Each B1 nearest-rank
   p95 (57th of 60) must be <= 500 ms. Require identical assignments across
   all three runs for each case and solver. Capture platform and Python metadata.
4. Preserve the raw files. Record any failure before changing the implementation
   and repeat the complete protocol in a fresh directory. A hard violation, bad
   optimum, false COMPLETE or overwritten published result blocks release.
5. Later formative check after approval: five new coordinators, a local computer,
   printed one-page guide, same synthetic seven-person case. From first opening
   the guide, generate the report and give the correct shortage and one affected
   block without coaching in <= 180 s. Target >= 4/5. Count non-completion as
   failure. Record only aggregate results. If consent or participation is missing,
   report unverified. A developer rehearsal cannot pass this gate.
