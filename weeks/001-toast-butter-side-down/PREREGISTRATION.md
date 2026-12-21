# Week 001 preregistration — Does Toast Really Land Butter-Side Down?

Status: frozen for the first analytical reproduction. No primary calculation had been run at freeze time.

Frozen: 2026-12-21 08:39 America/Chicago  
Claim origin: human-provided

## Claim

Toast is more likely to land butter-side down than butter-side up when it falls from a table.

## Hypothesis and null

For a butter-side-up slice that tips/tumbles off a table under specified household-scale conditions, the landing outcome is more often butter-side down than butter-side up.

The null is that, under the same defined conditions, the outcome is not biased toward butter-side down. This must not be conflated with Matthews’s separate toss-in-air experiment.

## Primary analysis

Independently implement Matthews (1995) equations (9) and (24) in plain local Python using the standard library. Recalculate (a) the minimum overhang parameter required to avoid the butter-side-down outcome at the paper’s reference ratio (R=h/a=15), and (b) the critical table height implied by the paper’s measured toast overhang parameter η=0.015 and (a=0.05\,m). Compare results to the paper’s rounded statements η > 0.06 and (h\sim3\,m).

The implementation will use:

- \(\alpha=\pi^2/[12(R-2)]\)
- \(\eta_{critical}=[1-\sqrt{1-12\alpha^2}]/(6\alpha)\), evaluated in an algebraically stable equivalent form
- \(h_{critical}=a[2+\pi^2(1+3\eta^2)/(12\eta)]\)
- Paper-reported baseline values: (h=0.75\,m), (a=0.05\,m), toast η=0.015, bread η=0.02, and (R=h/a=15).

The calculation is a reproduction of a stated analytical model, not an independent physical experiment and not a population probability estimate. If the necessary distribution of household launch conditions is unavailable, the broad “more likely” claim remains unresolved even if the model reproduces the conditional mechanism.

## Sensitivity set

Run the same deterministic threshold calculation for the full Cartesian grid of (h\in\{0.50,0.75,1.00,1.50,3.00\}\,m), (a\in\{0.04,0.05,0.06\}\,m), and η ∈ {0.015, 0.02}. These dimension values are explicitly analyst-selected sensitivity cases around the paper’s 5 cm half-length; they are not a measured household distribution. Report whether η is above/below the model’s critical threshold for each case. Do not interpret the share of grid cells as a real-world probability.

## Other research questions (evidence review, not extra primary calculations)

- Butter: report what Matthews says about butter mass, inertia, and aerodynamics. The homogeneous-lamina threshold model has no butter term and cannot independently test arbitrary spread placement or mass distribution.
- Initial rotation/launch: distinguish the paper’s assumed edge-tipping setup from free tosses and discuss the paper’s horizontal-velocity analysis. Do not extrapolate beyond equations/values inspected.
- Original experiment: no raw trial data/full protocol for the reported 300 tosses has been located, so do not claim an independent reproduction of those observations.
- Scope: identify conditions that make the paper’s conditional prediction false (e.g. its calculated high-table threshold) without turning this into a household-frequency estimate.

## Evidence review

Read primary papers and record what conditions they actually tested. Treat Matthews’s reported 300 tosses and his table-edge lamina model as distinct evidence.

## Outcomes and verdict rubric

- **Supported, conditional:** the model is independently reproduced and predicts butter-side-down outcomes under the paper’s stated edge-tumble baseline, while clearly bounded to those assumptions.
- **Extended:** outcomes change across height, geometry or launch conditions; state those conditions.
- **Inconclusive / not decidable:** the model does not establish a real-world probability because typical launch-condition frequencies are unavailable, or source/model assumptions materially control the conclusion.
- **Refuted:** use only if inspected evidence and a preregistered analysis contradict the claim for the defined scope.

The general household claim cannot receive a high-confidence probability verdict from a deterministic model alone.

## Stopping rule

Use the equations and published parameter values needed to reproduce the baseline plus the fixed sensitivity set above. Stop if the implementation agrees with the stated baseline within rounding and the sensitivities are complete, or if required model details/inputs cannot be recovered. Do not expand into a complex simulation or invent household parameter distributions.

## Limitations

The model idealizes toast as a rigid homogeneous rectangular lamina, abstracts away much of the launch process, and uses particular table/toast dimensions and measured contact values. Real bread geometry, mass distribution, butter placement, rebound, airflow, and how an object is knocked off the table may differ. Model results describe the model, not automatically real-world frequencies.

## What would change the conclusion

Recoverable trial-level data from a representative table-edge experiment, a validated distribution of household launch conditions, or an independent replicated physical study could support or weaken the broad probability claim.
