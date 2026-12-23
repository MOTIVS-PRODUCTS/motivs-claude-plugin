# Anthropic submission and release

The 0.7.10 report cleared the previous text finding but added a person-approval
refusal. The historical 0.7.11 candidate corrected contradictory runtime guidance;
see [the runtime-boundary review](development/directory-review-0.7.10.md).
The exact behavior matched by the new private check remains unknown.

Earlier text-filter research and the 0.7.10 candidate are recorded in
[the 0.7.9 text-refusal research](development/directory-review-0.7.9.md).

The expanded 0.7.8 refusal and the narrow 0.7.9 correction are reviewed in
[the remaining-finding audit](development/directory-review-0.7.8.md). That audit
distinguishes confirmed package defects, private-scanner hypotheses and checks
that cannot establish directory acceptance.

## Status

The owner supplied the current portal listing showing the existing Motivs plugin
and its MCP connector as published. Version **0.11.0** was refused by the directory policy on changed text with code
examples; its security scan passed. Version **0.11.1** replaces those examples
with property tables and plain-language adapter documentation. This is a new
candidate for the existing plugin, not evidence of directory acceptance.
The owner then supplied a 0.11.1 refusal for a new web address, with another
passing security scan. Version **0.11.2** uses breadcrumb property navigation
and removes two unnecessary address-shaped examples. Actual public HTTPS
addresses and the production connection remain unchanged.
The owner also supplied refusals for 0.11.2 and 0.11.3 with the same new-address
finding. The serving version remains 0.7.11. Candidate **0.11.4** restores the
serving version's complete installed file inventory and preserves the full new
contracts as sections of an existing document. This is not a confirmed private
matcher diagnosis or directory approval; see the
[full-package audit](development/directory-review-0.11.4.md).
The owner supplied the completed 0.11.4 refusal for the same new-address finding.
Its security scan passed, and the expanded finding names no file or address.
Candidate **0.11.5** closes a confirmed gap in the maintainer comparison: arbitrary
numeric version-shaped text was exempted in every file. The manifest's exact
version property is now the only release-metadata exception; other dotted tokens
must already occur in that same file in the serving source. The current version
is no longer duplicated in the package README or current release-note headings.
All skill/reference contents and actual destinations are unchanged from 0.11.4.
This isolates a possible numeric-address false positive, not a proven diagnosis
or directory acceptance. See the [release-metadata audit](development/directory-review-0.11.5.md).
Historical 0.7.x findings remain below as history. Local checks cover package
structure and selected invariants only; they do not establish live workflow
success, legal compliance, or Anthropic approval.
No reviewer account, compliance attestation, or demo evidence is supplied here.

## Source and identity

- Repository: `MOTIVS-PRODUCTS/motivs-claude-plugin`.
- Plugin path: `plugins/motivs`. Enter it explicitly in the portal.
- Publisher: **MOTIVS OÜ**, the company behind [motivs.ai](https://motivs.ai).
  Motivs is the product and company brand; keep the identifier and display name.
- Plugin and marketplace name: `motivs`. Preserve this identity for updates.
- Current package version: `0.11.5`; increase it for every shipped package change.
- First source candidate: merge the reviewed release PR, then validate the exact
  resulting commit on `main`. Record that commit and version with the submission.
- The methodology comes from the reviewed Flow production profile. The Claude
  sync command applies explicit prose adaptations and presents structural examples
  as documentation tables, retaining their exact settings. Adapter execution stays
  inside Motivs; no executable helper enters the package.
  [The 0.11.2 review](development/directory-review-0.11.2.md) records the exact
  source refusal, presentation changes and verification limits.
  Preserve current `access.can_pin`, the workspace Owner correction, exact
  contract/source binding and metadata-only boundaries.
- The public repository contains no review credentials. Provide any required
  access through the portal's intended private process, never through Git.

## Local preflight

Run from the repository root:

```sh
python3 scripts/check_package.py
claude plugin validate . --strict
claude plugin validate plugins/motivs --strict
```

With Claude Code 2.1.305 or later, also run the available directory subset:

```sh
claude plugin validate plugins/motivs --profile directory --strict --json
```

It does not compare the package against the portal's private stored live-version
state. A passing directory profile still cannot establish that an update will
clear the new-address finding.

The first validator command covers the marketplace manifest; the second checks
the installable plugin manifest explicitly. Use a current Claude Code version that recognizes
the directory listing fields.
Review the diff, license, README, public support and policy links, and runtime
instructions. Keep private notes, credentials, OS metadata, generated ZIPs,
dependency folders, and build artifacts out of the source repository.

The Python checker uses tracked files plus non-ignored untracked files inside
`plugins/motivs`, so stage all intended files before release. It also checks that
the root marketplace resolves to that folder. Maintainer tooling, CI and this guide
stay outside the installed package. Original Python helpers stay in
`development/helpers` for maintainers only and are not referenced or fetched by
the installed skill. It checks structure, endpoint identity, paths,
file limits, icon format, reference existence, allowed text/image types and selected access
and privacy rules. It does not perform a security audit or the portal's full scan.

## Live acceptance checklist

Publisher evidence required before publication:

- [ ] Provide the reviewer testing account and sample data through the portal's
      private process; never store the credentials in this repository.
- [ ] Demonstrate the three README request scenarios against suitable reviewer
      resources and record results. Example prompt text is not live acceptance.
- [ ] Verify the directory status for the exact declared remote connector;
      a DEV connector listing does not establish approval for the public host.
- [ ] Verify live OAuth/TLS and tool annotations, including titles and read-only/
      destructive hints, through an authorized review process. Static package
      validation does not establish these server properties.

These are required manual checks for this release, not claims of tests already
performed. Use isolated test resources and synthetic examples in Motivs. Record
host version, package version, exact source commit, expected result, actual result,
and evidence for each case. Keep credentials and protected contents out of evidence.

- [ ] Clean install and OAuth on each intended host: confirm workspace, role, and
      scopes without exposing profile details. Check the expected skill is loaded.
- [ ] Find an editable draft by exact name, confirm its brief, build a candidate,
      validate it, and deliver its authenticated Motivs URL.
- [ ] Repair a failed candidate from its exact source and failed run; the working
      version stays unchanged until explicitly selected by an authorized user.
- [ ] Owner and shared editor discovery use current capabilities. A run-only
      member is refused editing and no unauthorized source is retrieved.
- [ ] Automation owner and workspace Owner can explicitly select a validated
      working version when `access.can_pin` is true. A delegated editor cannot.
- [ ] Two edits from the same parent produce independent candidates. Validating
      either does not implicitly publish, overwrite, or reparent the other.
- [ ] An archived or inaccessible resource is described as unavailable. The skill
      does not create a substitute, restore it, or change workspace to bypass access.
- [ ] A revoked grant or stopped run cannot be bypassed through old links, retries,
      another version, or repair output. Current authorized resources still work.
- [ ] Owner administration does not expose another person's protected results.
- [ ] Protected examples, raw logs, cell values, and finished reports are never
      requested in the assistant conversation. Reports are delivered in Motivs.
- [ ] Password reset/revocation requires normal reauthorization when rejected.
      Reconnect through client settings, verify the workspace, and repeat a read.

## First submission

1. Use the intended publisher organization at
   [the developer portal](https://claude.ai/directory/manage). The first
   organization to submit this repository folder owns its directory listing.
2. Connect a GitHub account with push access. Choose **Plugin bundle**, the
   repository above, the plugin path `plugins/motivs`, and the reviewed branch or tag. If using
   `main`, confirm the merged commit is the intended release.
3. Run portal **Validate**. Resolve blocking findings and revalidate the new
   commit. A local pass does not replace portal validation or its security scan.
4. Submit the owned remote MCP server separately as an **MCP connector**, using
   `https://mcp.motivs.ai/mcp` and the same publisher organization. Check for an
   existing connector listing first; do not create a duplicate.
5. Review the listing fields from `plugin.json`. The responsible owner supplies
   the compliance contact, truthful data handling answers, required attestations,
   and any reviewer instructions requested by the portal. Do not invent evidence.
6. Review the publication/update setting before submission. Record portal status,
   exact source commit, package version, and all remaining findings. Publish only
   after the responsible owner approves the concrete listing and review result.

## Current portal findings

The first validation of 0.7.2 passed structure checks and reported policy holds.
The maintainer checker was then inside the installable root and read the manifest
and icon for preflight checks. In 0.7.3 that checker and CI stay outside the plugin
folder. The logo is still declared by the manifest and displayed with normal
Markdown image syntax. No plugin code executes the logo.

The name Motivs is intentional: it is the product and company brand of MOTIVS OÜ,
whose public product website is https://motivs.ai. If the directory flags a similar
name, provide this publisher context through its review process. Do not rename
the brand, claim registered trademark rights, or claim organization verification
without supporting evidence. Manual approval may still be required.

Directory listing URLs and the icon are intentional metadata, even if a released
Claude Code build ignores them at load time. Keep them.

The portal subsequently refused local executable files for the current
non-Verified publisher. Version 0.7.4 removes the three Python helpers from the
installed package and replaces their workflow dependencies with platform-side
validation. They are not renamed to text, embedded as complete runnable programs,
or fetched from another location by the skill. Original maintainer utilities live
outside the submitted plugin folder. No Verified-organization status is claimed.

Only supported Markdown, text, JSON, YAML and image files belong in the plugin
folder. Text must be UTF-8, contain no NUL bytes and not start with a shebang. Do
not include package-manager configuration, dependency installers or executable
permission bits. The source checker rejects these regressions before CI passes.
The portal result remains authoritative; a local pass is not clearance.

After merge, confirm the source path in the existing form to `plugins/motivs` and
choose Re-validate. A local check cannot establish that either hold disappeared.
Do not submit a second listing or mark the package approved based on this change.

## Updates and rollback

A listing follows its configured branch or tag. New commits can trigger scans
and, depending on its publication setting, publication. Review that setting before
merging future changes. Revalidate the exact commit; earlier validation does not
cover later edits.

For a package rollback, revert the package content in a reviewed PR and assign a
new higher version so clients can receive the correction. Record both source
commits. Restoring this plugin does not roll back the hosted platform, its
migrations, users, automations, or reports; those have a separate release process.

## Official references

- [Submission](https://claude.com/docs/plugins/submit)
- [Pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist)
- [Manifest reference](https://code.claude.com/docs/en/plugins-reference)

Requirements and portal results can change; check these references again when
submitting. This checklist does not promise acceptance or a review deadline.

## Directory-policy correction, 2026-12-13

The supplied portal report refused version 0.7.4 at commit
`0a2cae0e61909292f0283cc89ae40a9cecc5e066` after its security scan passed. It
flagged the listing image path, an image reference in README, and four listing
URL fields. This is a directory-policy decision, not a reported failed security
scan or evidence that the image contains executable code.

Source inspection found only the manifest icon and a normal Markdown image in
README referring to the original logo. There are no installed executable helpers,
hooks or local server commands. Claude Code 2.1.304 accepts the old manifest with
`--strict`. The public manifest reference now explicitly supports the icon and all
four listing URLs (older validators can warn about them). Keep those URLs.

Version 0.7.5 moves the unchanged icon to `.claude-plugin/icon.png`, the location
recommended in this portal report, and declares `./.claude-plugin/icon.png` in the
manifest. README no longer embeds or names the image. No binary is renamed to text,
no code is hidden in the image, and no omitted helper is downloaded. The preflight
checks this package's metadata-only image usage and required HTTPS listing URLs.
The skill and `.mcp.json` remain byte-identical to 0.7.4. Nothing is deployed to
the hosted service by this package correction.

### Recheck the existing submission after merge

1. Keep repository `MOTIVS-PRODUCTS/motivs-claude-plugin`, plugin folder
   `plugins/motivs`, tracked branch `main`, and the same publisher/submission.
2. Select **Check for new commits** or **Submit latest version**, as offered by
   the existing portal. Confirm the new version is **0.7.5** and record its actual
   merged commit. The old 0.7.4 report will not change retrospectively.
3. Run **Re-validate** if offered and inspect the new version's findings. A local
   validator pass is not the directory scan or a publication guarantee.
4. If the submission itself is rejected and offers **Resubmit for review**, use
   that path. Do not withdraw or create another listing as the first step.
5. If the corrected, never-published version is still refused, preserve its full
   report and exact commit. Use the existing appeal/help path, or follow the
   portal's explicit withdraw-and-resubmit advice only after reviewing its effect
   on any open appeal. Withdrawal closes an open appeal; it is not done by this PR.

The separate MCP connector visible as in review in the supplied screenshot is a
separate submission for `mcp.dev.motivs.ai`. This package declares
`mcp.motivs.ai`. Verify the connector submission for that exact declared endpoint
before a public release; do not silently swap an endpoint or assume approval of
DEV covers production. No connector or production environment is modified here.

Official references rechecked on 2026-12-13:
- https://claude.com/docs/plugins/pre-submission-checklist
- https://code.claude.com/docs/en/plugins/manifest-reference#directory-listing-fields
- https://claude.com/docs/plugins/submit

## Instruction-text adaptation, 2026-12-13 (0.7.6)

The owner supplied the fresh refusal for 0.7.5 at commit
`5b8b30d3a738c8adbbbcd6da3b4c5a6185b9492b`. The previous executable/image findings
were absent; the security scan passed. The new refusal concerns commands or web
addresses in plugin text. Its message explicitly says the match can flag harmless
words. This section describes a compatibility attempt, not directory clearance.

### Changes

- Remove user setup commands and cross-references to configuration/release files
  from the delivered page. Keep service/support/privacy/terms links only in the
  allowed top-level user page, unchanged license and supported listing metadata.
- Express privacy restrictions and result delivery in clear prose. No encoding,
  hidden instructions, generated instructions or runtime fetch of omitted text.
- Replace old local Marimo command/smoke-runner advice with source/adapter checks
  and protected execution of the exact candidate through Motivs. This resolves
  contradictions with the already established instruction-only execution rule.
- Remove only the redundant `mcpServers` path from the plugin manifest. The same
  `.mcp.json` remains at the standard plugin root, which Claude discovers without
  that override. The endpoint and complete file bytes are unchanged. Keep the
  explicit `skills` path, the same skill identity and all references.
- Use plain relative Markdown links for bundled references, verified to remain
  inside the skill. No external address occurs in that guidance. Keep technical
  API identifiers, generated artifact names, adapters and manifest schemas intact.
- Keep concise release notes inside the package and preserve the full previous
  history at `development/package-history-through-0.7.5.md`, outside the plugin.
  The skill does not reference or retrieve that maintainer record.

### Compatibility evidence

- The entire nine-step privacy-first workflow is byte-identical to 0.7.5.
- The complete collaboration/versions reference is byte-identical, including
  current permissions, workspace Owner pin authority, revocation and stop rules.
- MCP configuration, product image and both licenses are byte-identical.
- Python adapter and result examples have identical parsed syntax trees. The
  manifest example changes only purpose/step wording, retaining every field,
  source binding, output ID and action. This does not change Flow's frontend.
- Claude Code 2.1.304 accepts the root marketplace and delivered plugin with
  `--strict`. It gives a non-verdict advisory about the deliberately omitted
  user setup command. Native negative validation proves that a malformed server URL in the standard
  MCP configuration is rejected, so discovery is not silently omitted.
- Twelve positive/negative policy tests pass locally. The native CLI check may be
  skipped in CI if the binary is absent; the CI report must retain that skip.
- Preflight retains all earlier checks and adds the 500 KiB total text budget,
  relative reference checks, hosted-execution/privacy invariants and targeted
  checks for the supplied text findings. It is not Anthropic's private scanner.

No ordinary automation run, authenticated MCP request, platform deployment,
connector registration, publication, appeal or review submission was performed.
Native host/OAuth end-to-end acceptance and the new portal result remain pending.

### Recheck this candidate

After the owner merges the reviewed PR, use the same existing submission, plugin
folder `plugins/motivs` and tracked branch. Confirm the new report says **0.7.6**
and records the actual merged commit. Do not equate older 0.7.5 findings with the
new version. Preserve all remaining findings, including notes, separately from
whether the directory accepts the version. Do not remove supported policy links
or weaken privacy/access rules merely to suppress a keyword match.

A new version may affect an existing appeal. Review the portal's notice before
sending it; no appeal is automatically cancelled by this PR before merge. If the
new scan still refuses required, documented functionality, use its exact report
for a targeted appeal rather than promising approval or silently dropping it.
The separate declared-server registration requirement remains unchanged.

References for standard discovery and declaration rules:
- https://code.claude.com/docs/en/plugins/manifest-reference#mcpservers
- https://code.claude.com/docs/en/plugins/manifest-reference#standard-layout
- https://claude.com/docs/plugins/pre-submission-checklist

## Focused prose revision, 2026-12-13 (0.7.7)

The owner supplied the fresh refusal for 0.7.6 at exact commit
`0e8ca3bc9de4ef3c9886d74ee424777a5e593a4e`. Its file finding now names only
SKILL and the architecture reference; manifest, release notes and change-management
are no longer named there. Security scanning again passed. Listing-field warnings
remain, as does the directory-policy refusal. The portal has not exposed a line
number or exact matched substring; do not claim a proven regex root cause.

Both remaining files contained optional schematic artifact listings. SKILL also
contained a final-answer template with placeholder link-like lines. Replace those
examples with clear prose requirements and keep the real artifact names, API
identifiers, backend adapter, manifest structure and validation obligations.
Remove named desktop-launcher examples from those two files while preserving the
explicit prohibition on local bundles and launchers. No text is encoded or hidden,
no file is disguised as another format and no omitted instruction is fetched.

This revision changes only those two guidance files plus release metadata,
maintainer checks/tests and this record. The full nine-step privacy-first workflow,
complete collaboration/versions reference, MCP configuration, product image and
licenses are unchanged from 0.7.6. Python/JSON adapter and manifest examples are
unchanged. This is a focused compatibility attempt, not a publication guarantee.

Preflight now rejects a return of the removed schematic rows and placeholder
handoff lines in those two documents. That regression test does not reproduce
Anthropic's private matcher. Current native validator and package checks remain
necessary but cannot establish directory acceptance or live host/OAuth behavior.
After the owner merges, review the new report for 0.7.7 and the actual merged
commit. Keep all remaining exact findings. If needed, ask the reviewer to identify
the offending fragment instead of weakening required privacy/access guidance.
The supported listing metadata and separate connector registration requirement
remain unchanged. This work does not send an appeal, publish a version, make an
authenticated MCP call or modify a hosted platform environment.

## Returned-navigation correction, 2026-12-13 (0.7.8)

The owner supplied the fresh refusal for 0.7.7 at commit
`c05e15ea4ccb6742abc0063508bf947c782ca59d`. The commands/web-addresses file finding
now names only SKILL; architecture is no longer named. Security scanning passed.
The report still gives no exact line/matched fragment. Supported listing-field
warnings remain. Do not equate their presence with a failed security scan.

SKILL alone retained three unnecessary address-shaped examples: an employee page
route, an internal run API route and a made-up absolute result path. Use the actual
authenticated automation page returned by Motivs instead of either route. This
also agrees with the existing rule that agents use MCP, not internal HTTP APIs.
The result example now uses `report_path`, explicitly defined as the actual file
created, reopened and verified within the runner-supplied output directory. The
output map key/schema and source adapter signature stay the same. No platform
route is renamed and no hosted service is changed.

The full nine-step privacy-first workflow, collaboration/versions reference, MCP
configuration, product image and licenses remain unchanged from 0.7.7. The manifest
example is unchanged. The only backend-result example change is replacing a
fabricated path constant with a binding to the real verified file. Add regressions
for the removed address examples and retained result/adapter structure.

This is a defensible documentation correction and a focused compatibility attempt;
it does not establish the portal's private matching rule or promise acceptance.
Native strict validation, package checks and local tests are not live OAuth or
ordinary-run acceptance. Check the new 0.7.8 report for its exact merged commit
on the existing submission after owner merge. Do not drop supported policy links,
source identifiers, permissions or validation obligations to silence a finding.
If required API terminology still triggers the filter, request precise reviewer
feedback with the exact report before further broad edits.
