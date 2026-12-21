# Week 001 results

Status: deterministic model reproduction complete; source review ongoing; no physical experiment or final verdict.

The independently implemented Matthews (1995) equations yield critical overhang η = 0.06404521488240178 at R = h/a = 15 (paper rounds to about 0.06). With source-reported toast η = 0.015 and half-length a = 0.05 m, critical height is 2.843407328905582 m (paper says about 3 m). The paper’s 0.75 m reference height predicts insufficient rotation to avoid butter-side-down under its idealized edge-tumble assumptions.

A fixed 30-case deterministic sensitivity grid is in `data/results.json`. Grid-cell counts are not probabilities. No household launch-condition distribution or physical trial data is available, so the broad probability claim remains unresolved. Reproduce with `python3 code/experiment.py`.
