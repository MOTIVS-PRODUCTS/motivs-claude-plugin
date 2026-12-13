# Review of the remaining 0.7.8 refusal

Source reviewed: `9cd1289785cd531984622a3973d65b609257c26b`, version 0.7.8,
plugin folder `plugins/motivs`. The owner supplied the portal report and expanded
screenshots. GitHub confirms this is the merge of PR 8; its tree equals the
previously checked PR source tree.

## Facts from the portal

- Security scan passed; directory policy refused the version.
- The two red AUTO_REFUSED findings concern commands or web addresses. Only
  `skills/excel-workflow-automation-builder/SKILL.md` is named.
- The expanded findings still do not identify a line or matched fragment.
- The expanded listing-field and icon warnings explicitly say no action is needed.
- The source tree has 25 files under the plugin folder. The portal reports 26
  fetched files. Its additional file is not identified in the supplied report;
  do not claim a byte-identical exported portal payload from this comparison.

## Review against the reported categories

| Reported category | Finding in the remaining skill |
| --- | --- |
| Shell, setup or package-manager commands | None found. Python adapter/result and JSON manifest examples describe generated hosted automation. |
| Direct web addresses, bare domains, email addresses | No direct web address or email found. Dotted artifact filenames and schema fields remain; these are not network destinations. |
| Variables such as a token or user configuration substitution | No dollar-prefixed variables or encoded character references found. Runtime parameter examples remain. |
| Settings/credential file names | No client settings or credential file names found. Generated automation artifact names, including its manifest and runner requirements, remain necessary. |
| Hooks, tool-grant switches, agent entry files | None of the named hook events, command-line switches or agent entry files found. |
| Non-plain links | All 13 Markdown links have plain relative destinations; their 10 unique targets exist inside the bundled skill. No external instruction fetch is required. |
| Hidden or encoded text | No unexpected control or Unicode format characters found. |
| Another AI agent | Three paragraphs still name a different client or direct the author to write a cross-client skill. This wording exists only in SKILL, not its references. |

The final row is a real instruction-quality defect missed by the earlier focused
checks. At lines 203 and 205 the Claude skill asks for a report proposed by Codex
and says "Codex should inspect the artifacts". At line 240 it tells the reader to
write a skill across a list of clients. The skill is already authored; these are
instructions for the wrong actor. The portal's generic explanation also mentions
steps that start another AI agent. This makes the wording a concrete remaining
candidate, but does not prove which private matching rule refused this version.

## Narrow correction in 0.7.9

Address the connected assistant in the use-case paragraphs. Replace the stale
skill-author paragraph with the intended runtime invariant: generated source and
metadata are independent of the client; builds and validation use the authenticated
Motivs connection. Keep the prohibition on requiring an assistant for routine runs.

Do not rename schema fields, move the same text to hide it from scanning, obscure
instructions, remove supported policy links, weaken privacy, or change the MCP
configuration. The nine-step privacy-first workflow, all 18 references, Python
and JSON examples, artifact names, permissions and validation rules remain unchanged.

## What these checks can establish

The package checker and regression tests cover selected source invariants. Strict
Claude CLI validation covers the plugin and marketplace format. Claude CLI 2.1.304
does not validate this standalone skill path: passing the folder reports no
manifest; passing SKILL.md treats it as JSON. Those invocation errors are not
evidence of a malformed skill or a reproduction of AUTO_REFUSED.

The publicly available Anthropic community scan action is a separate AI-based
review and static launcher-pin check. Its README says the public review prompt
does not enumerate detection heuristics and consumers may supply private prompts.
It does not publish the exact deterministic text matcher from this portal report.
No paid model scan or authenticated platform workflow was started.

The new candidate is a controlled correction of one remaining instruction class,
not an established directory fix. Only a fresh portal report can establish whether
it resolves AUTO_REFUSED. If it does not, the report and this audit support asking
Anthropic for the matched fragment rather than guessing at more API terminology.
An appeal for an earlier version can be superseded by a new commit; the owner
chooses the submission action. No appeal or submission was sent during this work.

Sources:

- https://claude.com/docs/plugins/pre-submission-checklist
- https://claude.com/docs/plugins/submit
- https://code.claude.com/docs/en/plugins/manifest-reference
- https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy
- https://github.com/anthropics/claude-plugins-community/tree/main/.github/actions/scan-plugins
