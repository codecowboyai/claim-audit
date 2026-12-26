# Week 001 results

Status: deterministic model reproduction complete; source review and adversarial review ongoing; no independently verified physical experiment or final verdict.

The independently implemented Matthews (1995) equations yield critical overhang η = 0.06404521488240178 at R = h/a = 15 (paper rounds to about 0.06). With source-reported toast η = 0.015 and half-length a = 0.05 m, critical height is 2.843407328905582 m (paper says about 3 m). The paper’s 0.75 m reference height predicts insufficient rotation to avoid butter-side-down under its idealized edge-tumble assumptions.

A fixed 30-case deterministic sensitivity grid is in `data/results.json`. Grid-cell counts are not probabilities. No household launch-condition distribution is available, so the broad probability claim remains unresolved. A post-preregistration human-reported physical observation is recorded in `THURSDAY.md` and `data/physical-observation.json`; its complete category counts are a later human report, not raw independently verifiable trial records, so they do not independently establish a household probability. Reproduce the analytical model with `python3 code/experiment.py`.
