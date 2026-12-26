# Friday adversarial review — 2026-12-25

## Usage and limits

Weekly and five-hour usage limits were not exposed; limits remain unknown. The review used only local Python standard-library calculations and public evidence. The computation was small and deterministic.

## Attempt to disprove the model result

- Independently recalculated the preregistered thresholds from the equations in `PREREGISTRATION.md`. Critical overhang at R=15 is 0.0640452148824; critical height for η=0.015 and a=0.05 m is 2.84340732891 m. Both match the committed output to displayed precision. No arithmetic mismatch was found.
- The preregistered grid itself contains counterexamples to any uniform prediction: at 3.0 m, the model predicts enough rotation for (a=0.04 m, η=0.015), (a=0.05 m, η=0.015), and (a=0.05 m, η=0.020); at a=0.06 m and η=0.015 it predicts insufficient rotation. This is a conditional threshold, not a household frequency estimate.
- A later human clarification supplied exact category counts at 0.90 m: 1.5 cm bread had 68/100 butter-side-down; 2.0 cm had 51/100 butter-side-down; 2.5 cm had 75/100 bread-side-down and 5/100 edge outcomes. The remaining 32, 49, and 20 attempts respectively were not described. The pattern still challenges extrapolation across bread thickness, but it cannot be treated as a complete outcome table or independently verified dataset.

## Assumptions and scope

The analytical result is conditional on an idealized homogeneous rigid lamina and a particular edge-tip setup. It does not model arbitrary butter placement, mass distribution, rebound, or the frequency of household launch conditions. The reported physical observation was added after preregistration and cannot establish the preregistered primary result or a general household probability. The newly supplied counts leave 32, 49, and 20 trials undescribed for thin, medium, and thick bread, respectively. Matthews’s reported free tosses are a different setup, and trial-level data/full protocol were not located. Cross (2022) was inspected only at abstract level, so detailed claims about its launch-condition findings remain unsupported pending full-text review.

## Citation and record audit

The dashboard headline values agree with `code/results.json`. `RESULTS.md` previously said there was no physical trial data, which became stale after the later Thursday report. This summary has been corrected below to distinguish the deterministic model reproduction from the post-preregistration, human-reported physical observation. The model output's `physical_experiment_run: false` remains correct for that calculation's scope.

## Conclusion

No demonstrated arithmetic error or implementation error was found in the published headline thresholds. The reproduced idealized model supports only a conditional mechanism and predicts conditions where that mechanism changes. The broad household probability claim remains unresolved. The reported bread-thickness pattern is a counterexample lead with incomplete outcome tallies, not reliable quantitative evidence as recorded.

## Next step

Review the full Cross (2022) paper, preserve the observation's approximate and post-preregistration caveats, and complete Saturday corrections before drafting a graded verdict. No numeric correction is warranted from this review.
