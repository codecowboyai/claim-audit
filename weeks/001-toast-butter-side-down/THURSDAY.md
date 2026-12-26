# Thursday session — 2026-12-24

## Usage and limits

Weekly and 5-hour limits were not exposed to this session. Recorded as unknown; computation stayed local, deterministic, and under one second.

## Preregistered primary experiment

The preregistration was already frozen on 2026-12-21 and the primary analytical reproduction had already been run that day. Thursday repeated the exact standard-library implementation without changing the protocol. It reproduced critical overhang η = 0.06404521488240178 at R=15 and critical table height 2.843407328905582 m for η=0.015 and a=0.05 m. These agree with the paper’s rounded η≈0.06 and h≈3 m.

## Sensitivity

The frozen Cartesian grid of 30 cases (five heights, three toast half-lengths, two overhang values) was rerun. Output matched the committed result JSON and SVG byte for byte. The grid is illustrative only; its cell counts are not real-world probabilities.

## Physical observation (human-reported; added after preregistration)

The researcher reports a physical drop experiment from 0.90 m using three porous white breads with nominal thicknesses 2.5 cm, 2.0 cm, and 1.5 cm and the same butter amount. Each piece was placed with about half of it overhanging the table edge, then gently pushed with a finger in the same way. The report says 100 attempts per bread (“по 100 попыток”); outcome proportions were approximate rather than exact trial-by-trial counts.

- Thin bread: about two thirds butter-side down.
- Middle thickness: approximately even between butter-side and bread-side down.
- Thick bread: about two thirds bread-side down; it often bounced and sometimes ended on an edge, reportedly around 5–7 of the 100 attempts; it is unclear whether those edge outcomes are included in the approximate side-down proportions.

Two supplied photos show the three bread samples with butter. They document setup/materials only and do not establish drop outcomes or counts. The observations are not part of the frozen analytical preregistration and cannot be treated as a blinded, independently verified dataset. The bread landed on the floor. Exact counts and outcome coding were not supplied; overhang distance and finger force were not measured.

## Scope and outcome

The idealized model supports a conditional edge-tumble mechanism at the paper’s reference setup and predicts a threshold near 2.84 m for the source-reported toast overhang. The new user-reported observation suggests bread thickness and/or bouncing may matter at 0.90 m, but approximate counts and unmeasured launch details prevent a reliable quantitative comparison. It does not establish household probability. The broad claim remains unresolved.


## Later correction to the reported outcome counts (2026-12-25)

The researcher later supplied exact category counts: thin bread (1.5 cm), 68/100 butter-side-down; medium bread (2.0 cm), 51/100 butter-side-down; thick bread (2.5 cm), 75/100 bread-side-down and 5/100 on an edge. The researcher then clarified that the remaining outcomes were on the opposite side for each bread: thin 32/100 bread-side-down, medium 49/100 bread-side-down, and thick 20/100 butter-side-down. Together with 5/100 thick-bread edge outcomes, these account for all 300 attempts. The complete counts remain post-preregistration, human-reported, and not independently verified.
