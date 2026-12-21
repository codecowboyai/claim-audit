# Claim Audit

One claim per week, tested in public through a preregistered method, open code, inspectable evidence, and a graded verdict. The current cycle is Week 001: toast butter-side-down claim; evidence review is active and no verdict is final.

## How to run

Install this skill in an agent environment by making `SKILL.md` available as the project's operating instructions. Each session reads `state/current.json` and the latest week evidence, then works only in this repository. Monday selection and preregistration lead through a Sunday verdict; preregistration must be frozen before the primary experiment.

Every scheduled or manual session flushes: append a timestamped, trigger-labeled entry to that week's `AGENT_LOG.md`, update `state/` to the current truth, commit and push this evidence repository, then publish refined presentation data to the separate dashboard and push it. Verify both pushes and the live dashboard. If evidence push fails, do not update the presentation. Log no-change sessions and failures too.

## Evidence

All methods, code, data, results, assumptions, sources, reviews, verdicts, and session logs live under `weeks/`; current status lives under `state/`.

## Collaboration

Open a GitHub Issue for sponsorship or collaboration: https://github.com/codecowboyai/claim-audit/issues

Live dashboard: https://ai-experiment-hub.pages.dev/claim-audit/
