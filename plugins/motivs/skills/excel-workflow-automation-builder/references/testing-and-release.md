# Testing And Release

Use this reference before declaring the notebook ready.

## In-Notebook Tests

Put tests inside the notebook, not in separate files by default.

Include a `run_self_checks()` function that verifies:

- Runtime capability detection works and warnings are visible.
- Required inputs can be detected.
- Required fields and aliases work.
- Type parsers preserve identifiers, dates, currency, percentages, and leading zeros.
- Duplicate and join controls behave as expected.
- DuckDB-backed reconciliation helpers work when DuckDB is available.
- Plain-Python and pandas validation checks enforce required fields, types, key uniqueness, nullability and business constraints without an extra validation package.
- Reconciliation controls catch failures.
- Report generation writes a valid output file.
- Generated output can be reopened and required sheets/control rows are present.
- Formula recalculation status is correctly reported as verified, not verified, not required, or externally required.
- Synthetic expected output matches within approved tolerances for the embedded self-check fixture.
- Ordinary reporting stays on `clean + reconcile` without advanced questions, methods, or controls.
- Selected planning methods satisfy every hard constraint or return an explicit infeasibility result.
- Selected prediction methods preserve time order, compare with required baselines, return a range, and fall back or refuse when their gate fails.
- Selected scenario methods reproduce with a fixed seed and demonstrate whether the action is stable or sensitive.
- Selected comparison methods preserve hard disqualifiers, confirmed directions, weights, missing-value rules, and deterministic ties.
- `analysis_summary`, when returned, uses `minimum-intelligence-v1` categorical values only.

Expose a `Run self-checks` control or run checks automatically before final output generation.

## Platform Source And Execution Checks

Review the source for the required top-level backend adapter before uploading.
That review does not prove import or execution success. Queue isolated validation
of the exact uploaded candidate through Motivs MCP, poll its run to a terminal
state, and use the returned structured source, adapter, execution and comparison
feedback. Never claim a local checker passed or run the generated automation in
the assistant host to replace platform validation.

Reopen and inspect generated workbooks inside the automation's own platform-side
self-checks. For formula-dependent reports, report whether a supported calculation
engine actually recalculated formulas; without that evidence, mark recalculation
as not verified. Protected outputs must remain in Motivs; never retrieve them into the assistant for checking.

## Platform Upload Checks

Before release:

- Create the automation source module with the exact base filename and Python file extension defined in the main skill.
- Create `manifest.json`.
- Create `requirements.txt`.
- Create `profile.json` only from permitted metadata supplied by the contract or structured validation feedback; never reconstruct protected platform profiles, source rows, values or exact source totals.
- Create `validation_report.json` with checks run, checks skipped, blockers, and formula recalculation status.
- Commit the confirmed build brief, upload artifacts through `add_automation_version` with that exact `contract_revision_id`, then queue protected isolated validation and poll the durable run record. The upload is only a candidate; report validation separately from the working pin. In collaboration workspaces a passed candidate is not used for runs until a user with current `access.can_pin` (the automation owner or workspace Owner) explicitly selects it in Motivs.
- Confirm automation ID, exact source and candidate IDs/numbers, change summary, contract revision ID, Motivs URL, validation status, and current pin. Never claim the candidate is used for runs without verifying the pin.
- Confirm protected-example execution passes and protected finished-report comparison passes when an example exists.
- Confirm the platform version validation status is `passed`, or report blockers and do not claim readiness.
- Confirm ordinary reporting validation omits `analysis_summary` and retains its previous response shape.
- For advanced workflows, confirm connected-tool validation includes only the platform-sanitized categorical `analysis_summary`; attempt numeric, free-text, field-name, path, and nested-object leakage before release.

Do not create or validate zip files, `Run.command`, `Run.bat`, desktop launchers, or local bundle folders as the handoff.

## Ready Definition

The automation is ready only when it is one contract-bound platform automation version with one notebook source file, uploaded to Motivs Platform, static checks pass, capability checks are reported, self-checks pass where runnable, protected-example execution passes, protected expected-output comparison passes when available, outputs reopen successfully, original files are untouched, critical issues block output, formula recalculation status is honest, and the platform URL is returned to the user.
