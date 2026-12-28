# Week 002 preregistration draft — Birthday paradox at 23 people

Status: Draft; not frozen. No primary calculation has been run.

Claim: If each of 23 people's birthdays is an independent, uniformly random draw from 365 days, the probability that at least two people share a birthday is greater than 50%.

Claim origin: Claim Audit topic bank #31 (“Birthday paradox thresholds under non-uniform birthdays”), narrowed on Monday 2026-12-28 to the standard, fully specified uniform 365-day case. The claim is a familiar probability result selected for transparent independent reproduction.

Hypothesis: The exact collision probability for 23 draws from 365 equiprobable days exceeds 1/2.

Null/alternative: H0: P(shared birthday | 23, independent uniform 365-day model) <= 1/2. H1: that probability is > 1/2.

Primary outcome: Exact model probability of at least one shared birthday among 23 people. The primary decision is whether the exact rational probability is strictly greater than 1/2.

Secondary outcomes: The corresponding probability for 22 people, and the smallest group size n in 1..365 whose exact collision probability is at least 1/2.

Data/model: No empirical dataset. Use exact counting under the stated model. The no-collision probability is the product (365/365) × (364/365) × ... × ((365-n+1)/365); collision probability is one minus this product. Recompute the no-collision count as the falling factorial 365!/(365-n)! divided by 365^n, using Python standard-library exact integers and fractions as an independent implementation check.

Assumptions: Each person has one birthday; all 365 non-leap days are equally likely; draws are mutually independent; leap day, twins, birth seasonality, and sampling effects are excluded. This is a conditional mathematical result, not an estimate for a particular real group.

Parameters and sources: Day count D=365; primary group size n=23; boundary check n=22. Columbia University lecture notes explain the counting setup and threshold: https://www.cs.columbia.edu/~gtchuang/discrete/lectures/Lecture17.pdf. Harvard Physics course solution presents the complement product: https://www.physics.harvard.edu/sites/g/files/omnuum6476/files/physics/files/sol46.pdf. These are methodological references, not input data.

Experiment procedure: After Tuesday source review and freeze, write a short deterministic Python 3 script using only the standard library. Calculate exact probabilities for n=22 and n=23 by the sequential product. Independently calculate each as 1 - Fraction(math.perm(365, n), 365**n); require exact equality. Search n=1..365 for the first probability at least 1/2. Report fractions and readable decimal percentages. Do not use Monte Carlo, external APIs, or installed dependencies.

Stopping rule: Stop once both exact calculation paths agree for n=22 and n=23 and the threshold search completes. If paths disagree, investigate and report the discrepancy before interpreting any result. Do not change the hypothesis or parameters after seeing the primary output.

Verdict rubric: Support the conditional claim if the exact n=23 probability is >1/2 and the n=22 check is <=1/2. Reject it if n=23 is <=1/2. Mark not decidable only if the exact calculation cannot be reproduced or validated. The verdict applies only to the stated mathematical model.

Limitations: The equal-likelihood and independence assumptions do not hold exactly in real birth records. This calculation does not answer the different question of whether someone shares one named person's birthday, nor does it establish real-world group frequencies.

What would change my mind: An exact, reproducible calculation showing P23 <= 1/2 under the frozen model, or a validated correction to the 365-day independent-uniform assumptions that changes the scope of the claim.
