# Week 001 evidence and assumptions

## Claim

Toast is more likely to land butter-side down than butter-side up when it falls from a table. Claim origin: human-provided. Status: evidence review; no final verdict.

## Sources reviewed

Matthews (1995), “Tumbling toast, Murphy’s Law and the fundamental constants,” *European Journal of Physics* 16, 172–176. DOI: https://doi.org/10.1088/0143-0807/16/4/005. Full text inspected. It models a rigid, rough, homogeneous rectangular lamina tipping from a table edge; source-reported toast dimensions are 10 cm × 7.3 cm × 1.5 cm, table height about 0.75 m, static friction about 0.25, and critical overhang parameter about 0.015. It separately reports 300 free-toss observations statistically indistinguishable from 50/50; trial-level data and complete protocol were not located, so those observations are not independently reproduced here.

Cross (2022), “Four different ways that toast can fall off a table,” *European Journal of Physics* 43, 035001. DOI: https://doi.org/10.1088/1361-6404/ac5383. Abstract inspected only; it examines four launch conditions using wood blocks. Full text remains to be reviewed.

## Assumptions and limitations

The analytical model assumes an idealized edge-tipping/tumbling setup, homogeneous lamina, butter-side-up initial condition, and no rebound. It does not estimate the distribution of household launch conditions, arbitrary butter placement, or real-world landing probability. A free toss, clean release, slide, and edge tip are distinct conditions. The parameter grid is analyst-selected sensitivity, not a population sample.

## Current interpretation

The preregistered Python reproduction matches Matthews’s rounded thresholds: critical overhang about 0.064 at R=15; critical height about 2.843 m for η=0.015 and half-length 0.05 m. At the paper’s 0.75 m baseline, the model predicts insufficient rotation to avoid butter-side-down. These conditional model outputs do not establish a general household probability. No physical experiment has run.
