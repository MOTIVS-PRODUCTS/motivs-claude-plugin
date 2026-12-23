# Release metadata after the repeated address refusal

The owner supplied the completed 0.11.4 report for merge c086bf41699e5f48cb56c4f681b7d79fb2e60f81. It passed security scanning and was refused for “Names a new web address”. Expanding the row supplies only generic advice and AUTO_REFUSED; there is no matched address, file or excerpt. Do not ask the owner to keep expanding it or claim the warning rows are the blocking result. Serving remains 0.7.11 at 1366139616d5702d13337ef2ba2cb5de3b3e4748.

## Independent checks

- The exact refused merge's plugin tree on GitHub is 0681b503126aa7daa6bb34a16cd67ce38a208088, identical to the locally checked plugin tree. The merge did not introduce an unreviewed plugin-content difference.
- The 25 installed file paths, seven explicit HTTPS destinations, individual-file address-shaped tokens and relative Markdown destinations were independently reconstructed from the serving Git objects, not just trusted from the fixture.
- The only new dotted tokens in the refused installed package are the new semantic release numbers in the manifest, README and changelog. Earlier assertions silently exempted every string matching three dot-separated decimal groups in every file. That means “no new address-shaped tokens” was too strong a description of those checks.
- The operating system's numeric-host parser accepts such strings as abbreviated IPv4: 0.11.4 becomes 0.11.0.4. This proves an ambiguous address-shaped representation exists; it does not prove that Anthropic uses that parser or that this is its match.
- The full repository has one added synthetic HTTPS destination outside the plugin, in a negative test. It was added in 0.11.2, after the same refusal already appeared in 0.11.1, so it cannot explain the first refusal. The negative test is retained.
- Official CLI 2.1.357, downloaded in an isolated temporary cache without changing the global installation, passes the strict directory profile for 0.11.4. The documented CLI runs only a subset of portal checks and has no documented live-version comparison argument. That pass is not approval.

## Controlled candidate

Keep the required semantic version in the manifest's version property. Remove its redundant Markdown occurrences: the README points to the manifest as authority, and the never-published candidate changelog headings become named sections of “Current package”. All existing note bodies and previously published history are preserved. No endpoint is encoded, hidden or removed; the same seven actual destinations and disclosures remain visible.

The maintainer comparison no longer exempts arbitrary numeric tokens. It ignores only the value of the exact manifest version property, then compares every other dotted token per file against the serving baseline. Reusing the version value in a description still fails. A new bare numeric address in Markdown fails. The LICENSE is now included in the independent per-file fixture.

All installed skill and reference bytes, the remote MCP definition, icon, license and non-version manifest properties remain identical to the refused 0.11.4 source. No Dashboard functionality, contract example, privacy/permission boundary or runtime instruction is removed. The production-profile sync remains reproducible.

This is a narrow test of the remaining numeric-text ambiguity. A new refusal would falsify this particular explanation; do not keep changing prose labels without new evidence. Only a fresh report for the exact merged commit can confirm directory acceptance, and only Published/Serving confirms release. No appeal, duplicate listing, credential change or policy weakening is part of this candidate.

## Verification

- All 37 regression tests pass, including the two new negative cases for numeric text outside the version property.
- The package preflight passes: 25 files, 369604 bytes. It now applies the per-file comparison during ordinary CI, not only in a standalone test.
- Strict marketplace validation and the isolated official CLI 2.1.357 strict directory profile pass, with no directory findings or incomplete checks.
- An independent comparison with the refused merge proves exactly three installed files differ: the manifest, README and changelog. All other 22 files are byte-identical; removing the version property makes the old and new manifests equal.
- Re-running the production-profile source sync preserves every installed skill/reference byte and produces the separate current provenance record.
- These are source-format and preservation results. No fresh portal verdict, hosted workflow, ordinary run, payment or production deployment is claimed.

Sources consulted on 2026-12-23:

- https://code.claude.com/docs/en/plugins/cli-reference#check-a-plugin-against-anthropics-directory
- https://claude.com/docs/plugins/pre-submission-checklist
- https://github.com/kLOsk/adloop/blob/f56e6d4982dbef1808702dd1a46b69ef57468c2c/scripts/plugins/build_claude_branch.py
- https://github.com/vetkuro/race-engineer/blob/cbb3f613e600f81887efd6c342cadd7973d72bbb/CHANGELOG.md

The two third-party sources describe other plugins' filename/dotted-field false positives, not a successful numeric-version fix. No third-party code was executed.
