# Directory presentation correction for 0.11.1

## Observed refusal

The owner supplied the completed report for 0.11.0 at commit
`c93361dd3c0af3bd7424b56c6bc1f1cc94a2374e`. Fetch and validation completed;
the security scan passed. Directory policy refused the changed text with code
examples in five references. The candidate was never live; the existing
published version was unaffected. Starting the check early was not the cause.

The report also listed five manifest fields. They are intentionally directory
listing metadata, not execution configuration: `icon`, `documentationUrl`,
`supportUrl`, `privacyPolicyUrl`, and `termsOfServiceUrl`. The current
[manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference#directory-listing-fields)
explicitly supports them. Preserve the icon, support and policy disclosures.
The image observation was a note that the image was accepted, not a blocking
code finding. Do not remove supported metadata merely to erase these messages.

## Correction

Version 0.11.1 changes the presentation of all 22 fenced examples in the five
reported references:

- 19 JSON structural illustrations become property tables, with every literal
  field/value and array position retained. They remain visible documentation,
  not encoded instructions or executable fragments.
- The callable and result mapping become plain-language adapter requirements,
  retaining parameter order, success conditions and real output-path binding.
- The proposed-rule label becomes an ordinary quotation.

All narrative outside those illustrations is retained verbatim. This includes
privacy, current resource authorization, immutable candidate/source/contract
binding, validation, working-pin selection, Dashboard kinds and viewer limits.
The main skill and all other reference files are unchanged. The production
remote MCP definition, plugin/skill identity and policy information are unchanged.
No executable component is introduced or hidden; no service, user resource or
hosted workflow is changed by this source correction.

The maintainer-only synchronizer applies the same presentation on future profile
syncs. Golden illustrations from 0.11.0 stay in test fixtures outside the installed
plugin. Regression tests compare every JSON setting and all surrounding narrative,
plus the adapter requirements. Package preflight rejects new fenced examples.

## Acceptance boundary

Local validation and regression checks do not implement Anthropic's private
directory policy. They cannot establish approval, publication, live host success
or a new security-scan result. Push this candidate to the existing tracked source
and use **Check for new commits** for the new commit. Do not keep rescanning the
refused 0.11.0 commit or claim that 0.11.1 is published before its report says so.

See the official [submission process](https://claude.com/docs/plugins/submit)
and [pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist).
