# Week 001 — Monday Evidence

Status: claim selected; preregistration frozen; first analytical model reproduction complete  
Claim: Toast is more likely to land butter-side down than butter-side up when it falls from a table.  
Phase: source review and deterministic model reproduction  
Updated: 2026-12-21 09:02 America/Chicago

## What changed today

- The human-provided claim was selected; topic-bank selection/scoring was skipped.
- Frozen the preregistration before running the primary calculation.
- Independently implemented Matthews (1995) equations (9) and (24) in local Python using the standard library.
- Ran one baseline reproduction and a fixed 30-case sensitivity grid; wrote `results.json` and `charts/critical-height.svg`.
- Added explicit scored alternatives to dashboard data: supermarket queue and rain exposure were deferred; topic-bank toast was merged with the human claim.
- No physical toast experiment was run.

## Evidence

- Matthews (1995), DOI [10.1088/0143-0807/16/4/005](https://doi.org/10.1088/0143-0807/16/4/005): idealized edge-tumble model and measured overhang/friction values; reported 300-toss observations are separate and statistically indistinguishable from 50/50.
- Cross (2022), DOI [10.1088/1361-6404/ac5383](https://doi.org/10.1088/1361-6404/ac5383): abstract inspected; four launch conditions with wood blocks. Full text remains to be read.
- Local implementation: `experiment.py`; calculations: `results.json`; chart: `charts/critical-height.svg`.

## Numbers

- At R=h/a=15, independent calculation gives critical overhang η ≈ 0.0640; the paper rounds to about 0.06. Reported toast η=0.015 is below it.
- With η=0.015 and a=0.05 m, Eq. 24 gives critical table height h≈2.843 m, consistent with “about 3 m”.
- These are conditional model outputs, not household probabilities.

## Failures or blockers

- Account limits were not exposed in this run; limits: unknown. Per instruction, work remained small. The repository contains a prior account snapshot (13% weekly, 0% five-hour at 08:34 CST), which is not a current reading.
- Trial-level data/full protocol for the separate 300 tosses was not located. Cross (2022) full text remains unread.
- The model omits arbitrary mass distributions, butter placement, rebound, and household launch-condition frequencies.

## Next step

- Read Cross (2022) if lawful accessible full text is available; seek usable independent physical data.
- Conduct adversarial review and keep broad probability claim unresolved without representative launch-condition frequencies.

## Human intervention

- Human supplied this claim and asked to skip topic selection; see `state/interventions.md`.
