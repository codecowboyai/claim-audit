# Week 002 — Monday Evidence — 2026-12-28

Status: selected; preregistration draft (not frozen)
Claim: Under independent, uniformly distributed birthdays across 365 days, 23 people give more than a 50% chance that at least two share a birthday.
Phase: Candidate scoring and preregistration draft
Updated: 2026-12-28 10:18 America/Chicago

## What changed today
- Collected six candidates from the existing topic bank and independent topic discovery; scored each from 0 to 5 on relatability, decidability, evidence access, originality, surprise, safety, cost/time, and visual clarity.
- Selected the birthday collision claim (topic bank #31), 37/40. It is exact under explicit assumptions, safe, inexpensive to calculate, and easy to visualize.
- Drafted the Week 002 preregistration. It remains unfrozen; Tuesday source review must happen before any primary calculation.

## Candidate scores

Scores are ordered: relatability, decidability, evidence access, originality, surprise, safety, low cost/time, visual clarity. Higher is better on every axis. Totals are a simple sum (maximum 40), computed with local Python 3.

| Candidate | Scores | Total | Decision |
|---|---:|---:|---|
| 23 uniform birthdays exceed 50% collision probability | 4, 5, 5, 3, 5, 5, 5, 5 | 37 | Selected: exact, bounded, reproducible, and easy to inspect. |
| Running in rain keeps you drier than walking | 4, 4, 4, 3, 4, 5, 4, 5 | 33 | Rejected: body geometry, wind, and rain angle make the broad claim underspecified; a useful test needs a bounded setup. |
| A coin toss can be made genuinely fair | 4, 4, 3, 4, 4, 5, 4, 4 | 32 | Rejected: “genuinely fair” and the toss mechanism need operational definitions and physical observations. |
| Shortest supermarket queue is not always fastest | 5, 3, 4, 3, 4, 5, 2, 4 | 30 | Rejected: a relevant published model reports results, but its full code is available by request and its cited public POS dataset does not cover the exact simulation window. |
| 10,000-step target began as a marketing convention | 5, 3, 4, 3, 4, 2, 3, 4 | 28 | Rejected: the historical claim is sourceable, but the popular wording mixes origin and health-efficacy claims and is less cleanly bounded for this week. |
| Cables spontaneously form knots | 4, 3, 2, 4, 4, 5, 2, 4 | 28 | Rejected: knot definition and agitation conditions vary, with weak accessible evidence for a compact primary test. |

## Evidence
- Columbia University discrete mathematics lecture gives the exact birthday-problem counting setup and the 23-person threshold: https://www.cs.columbia.edu/~gtchuang/discrete/lectures/Lecture17.pdf
- Harvard Physics solution gives the complement-product derivation and reports 50.7% at 23: https://www.physics.harvard.edu/sites/g/files/omnuum6476/files/physics/files/sol46.pdf
- These sources establish that the claim is inspectable and help frame assumptions; their reported numerical answer is not treated as this audit's primary result.
- Dashboard was not edited today. The canonical evidence record must be pushed first; presentation synchronization follows that push.

## Numbers
- Candidate count: 6.
- Selected score: 37/40.
- Weekly and five-hour usage limits: unknown (not exposed); session kept small.
- No primary probability calculation, simulation, or experiment was run.

## Failures or blockers
- The shell command `python` was unavailable. The deterministic scoring script was rerun successfully with `python3`; candidate scores above are from that successful run.
- No canonical publication blocker identified yet; the evidence and presentation flush remains pending.

## Next step
- Tuesday: inspect the exact model assumptions and source derivation, then freeze the preregistration before running the primary calculation.

## Human intervention
- None.
