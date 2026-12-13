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
| Chat-file exception | Workflow discovery permits directly inspecting user-supplied chat files if the organization agrees, contradicting the main metadata-only workflow. | Route those files to Motivs intake; no direct file-content inspection by the AI host. |
| Error/profile/probe channels | Generic error instructions mention values and rows; optional profiles mention deliberately shared inputs. | Separate authenticated employee details from metadata-safe assistant feedback; profiles use permitted metadata, and sanitizer probes use synthetic sentinels only inside Motivs. |
| Draft evidence | Discovery ambiguously requires a prior complete run. | Protected input examples support a draft; ordinary runs are not a prerequisite. Report absent finished-output examples as unverified. |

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

- Package preflight and 21 local regression tests pass. New negative cases reject
  the old extra-framework and employee-host recommendations and require explicit
  credential/returned-data and metadata-only intake boundaries.
- Claude CLI 2.1.304 strict marketplace and plugin validation pass.
- Comparison with the baseline confirms the nine-step workflow, Python/JSON
  examples, relative reference destinations, MCP configuration, product image,
  license and full collaboration/pin reference are unchanged.
- The Agent Bridge's tool workflow and scopes are unchanged. Manifest metadata
  changes only the release version to 0.7.11.
- All 20 Python/JSON code blocks across the skill and references and all 18
  relative reference destinations are unchanged. Frontmatter identity/description,
  the entire verification catalogue and collaboration reference are unchanged.
- Protected checks, unavailable-capability blockers, output validation and
  explicit pin selection remain mandatory. No existing automation code or stored
  version is changed by editing this instruction package.

These are static/source checks, not a live workflow, OAuth or portal result.
No hosted production or DEV request, credential handling, ordinary run, appeal,
submission or publication was performed. Only a fresh directory report can show
whether the narrowed instructions resolve the person-approval refusal. Necessary
authentication and the declared metadata/source exchange must remain transparent
even if the directory ultimately requires a reviewer to approve them.

## Publisher prerequisites still requiring portal evidence

The README now supplies three example request scenarios for sales reporting,
inventory reconciliation and repair. They are not represented as live reviewer
acceptance evidence. This review did not verify whether a testing account with
sample data or three demonstrated cases have been supplied through the portal.
Do not put reviewer credentials in the repository.

The package validator also cannot establish the owned remote connector's current
directory approval, live TLS/OAuth behavior or tool annotations. Verify the exact
declared endpoint when assessing the connector listing; a DEV listing is not
evidence for the public endpoint. No server request or listing change was made.
