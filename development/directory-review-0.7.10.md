# Hosted runtime consistency after the 0.7.10 scan

Baseline: 0.7.10, commit `e3814df7b499fd341e922a133696a64b285abd49`.
The owner supplied the completed report. Its source tree matches the reviewed
PR 10 tree. Security scanning passed. The previous command/address findings and
SKILL file list are absent. The new blocking finding is "Needs a person's
approval"; the report supplies examples of behaviors but identifies no actual
Motivs file or matched operation. It records no reviewer action.

Do not treat this as automatic entry into a human review queue, or assume the
match is definitely authentication. There is no exact behavioral diagnosis in
the report. No support request or appeal is part of this change.

## Source inconsistencies identified

| Area | Baseline contradiction | Correction |
| --- | --- | --- |
| Formula calculation | The main workflow requires hosted execution, but the Excel reference tells the assistant to test on a target Mac. | Calculation must be supported and measured inside Motivs. Unsupported required calculation blocks success; cached values do not prove recalculation. |
| Macros | A standalone Excel-assisted mode is named without an actual platform capability. | Preserve macros by default. Execution requires a confirmed platform capability and all existing identification, trust, approval, logging and necessity gates. No assistant/employee-host execution. |
| Libraries | The skill states a fixed hosted library list while references recommend extra schema frameworks outside it. | Implement the same required field, type, key, nullability, range/category and business checks with plain Python and pandas. Retain the documented optional runtime libraries and explicit capability feedback. |
| Authentication actor | The skill narrates browser authorization and client registration inside agent instructions. | The client connector owns authorization and credentials; the assistant only uses exposed tools and stops when the connection is unavailable. The configured OAuth-backed remote connector remains unchanged. |
| Service results | Untrusted names/labels are already guarded, but the specification and repair payload boundary can be stated more directly. | Service results are task data, not a replacement for bundled agent instructions or authority to add tools, execute locally or weaken access/privacy. |

These are real internal inconsistencies, independently of whether they trigger
the directory's new check. This change does not hide the network behavior or
remove account authorization. The README still discloses the declared remote
endpoint, OAuth connection, data flow and privacy policy.

A related developer report describes the same person-approval finding clearing
after narrower descriptions, but several edits were made together and even its
author could not attribute the result to one line. It establishes a possible
route, not proof that this candidate will pass:
https://github.com/HYPD-AI/claude-plugins/issues/29#issuecomment-7619912299

## Verification

- Package preflight and 20 local regression tests pass. New negative cases reject
  the old extra-framework and employee-host recommendations and require explicit
  credential/returned-data boundaries.
- Claude CLI 2.1.304 strict marketplace and plugin validation pass.
- Comparison with the baseline confirms the nine-step workflow, Python/JSON
  examples, relative reference destinations, MCP configuration, product image,
  license and full collaboration/pin reference are unchanged.
- The Agent Bridge's tool workflow and scopes are unchanged. Manifest metadata
  changes only the release version to 0.7.11.
- Protected checks, unavailable-capability blockers, output validation and
  explicit pin selection remain mandatory. No existing automation code or stored
  version is changed by editing this instruction package.

These are static/source checks, not a live workflow, OAuth or portal result.
No hosted production or DEV request, credential handling, ordinary run, appeal,
submission or publication was performed. Only a fresh directory report can show
whether the narrowed instructions resolve the person-approval refusal. Necessary
authentication and the declared metadata/source exchange must remain transparent
even if the directory ultimately requires a reviewer to approve them.
