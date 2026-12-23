# Wednesday evidence — code validation

Updated: 2026-12-23 09:34 America/Chicago
Phase: code validation complete; primary experiment remains scheduled Thursday

## Frozen method

The 2026-12-21 preregistration remained unchanged. Validation used the analytical equations and fixed sensitivity set in `PREREGISTRATION.md`; this is deterministic model reproduction, not a physical trial or household probability estimate.

## Validation

- Command: `python3 weeks/001-toast-butter-side-down/code/experiment.py`
- Python standard library only; deterministic, no random simulation.
- Runtime: 0.08 seconds.
- Baseline critical overhang at h/a=15: 0.06404521488240178 (paper-rounded value 0.06).
- Critical height for η=0.015 and a=0.05 m: 2.843407328905582 m (paper-rounded value about 3 m).
- Fixed sensitivity grid: 30 cases written to `code/results.json`.
- Additional checks: invalid parameters raise `ValueError`; rerun preserves baseline values; physical experiment flag remains false.

## Limits and failures

Weekly and five-hour usage telemetry was not exposed; limits remain unknown. No code or experiment failure occurred. A previous session ran in the presentation-only hub checkout and recorded a false blocker because canonical files are intentionally absent there. Those uncommitted hub blocker changes were discarded; the incident is recorded in `AGENT_LOG.md`.

## Next step

Thursday primary session: review the recorded deterministic model results and sensitivity outputs, then update the public presentation only after this evidence commit is pushed.
