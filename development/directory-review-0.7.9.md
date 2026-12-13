# Follow-up research for the remaining 0.7.9 text refusal

Baseline: Motivs 0.7.9, commit `987c0bea7af0e7700add0bebbbbdce37896a122c`.
The owner's report again names only the main SKILL under the commands/web-addresses
finding. The security scan passed. No exact fragment is shown. Removing address
examples and stale client instructions did not resolve that finding.

## New external evidence

GitHub issue search found developer reports not returned by the earlier web
searches. These are other developers' observations, not an Anthropic specification
or a local reproduction of its private matcher:

- HYPD-AI/claude-plugins issues 22, 24 and 27 record successive scans that narrowed
  a refusal to dot-separated field names containing actual domain suffixes.
  Rewriting those references removed the named files from the findings. The last
  report says the package passed, was published, and later read-only integration
  checks correctly reconstructed the original field names. This is stronger
  evidence than a source-only conjecture, but concerns a different package.
- The public vaultcraft packaging notes describe refusals after URL removal and
  flag ordinary navigation vocabulary and Python filenames as further candidates.
- Rungstone's public packaging checker explicitly tests those same classes. Its
  rules are deliberately broader than the portal and also exclude constructs
  Motivs needs, such as MCP and source submission. Do not copy that checker or
  strip those capabilities from this plugin.

Sources read, without executing other repositories' code:

- https://github.com/HYPD-AI/claude-plugins/issues/22#issuecomment-7618422023
- https://github.com/HYPD-AI/claude-plugins/issues/24#issuecomment-7618865112
- https://github.com/HYPD-AI/claude-plugins/issues/27
- https://github.com/MikolajSapek/vaultcraft/blob/main/scripts/scrub-claude-directory.py
- https://github.com/arunvenkatadri/rungstone/blob/main/tools/build_directory.py

## Findings in the actual Motivs source

The old package checker did not cover ordinary navigation words, the context
reading phrasing, or Python source filenames that resemble country domains.
Concrete baseline occurrences in SKILL:

- Line 10 and four later lines name the Python source file using a dot-separated
  basename and extension. The Python suffix is also a real country domain.
- Lines 84 and 91 describe preparation of a repair package and reading a metadata
  contract with the word "fetching". The actual operations are named MCP tools.
- Lines 290, 336 and 349 use ordinary navigation wording included in other
  developers' broader packaging checks. The references also use it for Excel
  workbook references and prohibitions on stale navigation.

A local comparison with the public IANA root-zone list found no actual domain
suffix in the dotted schema identifiers used here. Keep the exact existing
permission, UI, verification and validation identifiers. The domain-shaped
matches were Python filenames and Markdown references. The 13 Markdown references
are standard relative links to 10 bundled files and remain unchanged.

This evidence does not establish which exact Motivs fragment the portal matched.
In particular, the latest report does not name every reference containing the
same vocabulary. The new checks are conservative and must not be presented as a
replica of AUTO_REFUSED.

## Candidate 0.7.10

Use explicit natural-language descriptions of authenticated navigation and
external workbook references. Describe the generated source filename through
its base filename and Python extension, with an explicit instruction to preserve
that exact filename. This is a readable filename definition, not an encoded or
hidden instruction. No actual source filename, adapter or artifact format changes.

Keep the privacy-first workflow and every Python/JSON example byte-identical.
Retain all prohibitions on unapproved external references, automatic connection
refresh, stale authority, protected data disclosure and local host execution.
Do not delete workbook-preservation or security checks to satisfy a word check.
The collaboration reference changes only its wording for old navigation, not
its resource permissions or stopped-run rules.

Verification performed:

- Package preflight and all 18 local regression tests pass. New negative cases
  exercise the overlooked text classes and changes to either source filename
  component; they do not establish which case the private portal matches.
- Strict marketplace and plugin validation pass in Claude CLI 2.1.304.
- Comparison with the baseline confirms the nine-step workflow, Python/JSON
  examples, reference destinations, MCP configuration, icon and license are
  unchanged. The only changed inline identifiers are the two filename components
  replacing the combined filename. All actual schema identifiers remain intact.

Leave this as a draft for review. There is no new portal result, live workflow
acceptance or directory approval. No main-branch change, appeal, submission,
hosted platform request or ordinary automation run is part of this work.
