# Week 001 results

Status: deterministic model reproduction and evidence review complete; graded verdict: supported, conditional for ordinary waist-height plate-slide falls.

The independently implemented Matthews (1995) equations yield critical overhang η = 0.06404521488240178 at R = h/a = 15 (paper rounds to about 0.06). With source-reported toast η = 0.015 and half-length a = 0.05 m, critical height is 2.843407328905582 m (paper says about 3 m). The paper’s 0.75 m reference height predicts insufficient rotation to avoid butter-side-down under its idealized edge-tumble assumptions.

A fixed 30-case deterministic sensitivity grid is in `data/results.json`. Grid-cell counts are not probabilities. No household launch-condition distribution is available, so the broad probability claim remains unresolved. Matthews (2001) reports a nationwide school experiment: 6,101/9,821 waist-height plate-slide drops landed butter-down (62.1%); the same paper reports 953/2,038 (46.8%) from 2.5 m. Aggregate school submissions and no trial-level records limit independent auditing. A separate post-preregistration human-reported 300-drop observation is in `THURSDAY.md` and `data/physical-observation.json`; it varies by thickness and is also not independently verified. Reproduce the analytical model with `python3 code/experiment.py`.
