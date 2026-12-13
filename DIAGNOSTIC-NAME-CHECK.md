# Diagnostic source only: skill-name check

Do not merge, publish, install, or use this branch to build a real automation.
It is a controlled comparison for the directory validator, not a release.

Baseline: Motivs 0.7.9, commit `987c0bea7af0e7700add0bebbbbdce37896a122c`.
The owner supplied a refusal naming SKILL.md under the commands/web-addresses
finding, without an exact matching fragment. The owner asked whether a skill
name might be responsible.

Only one variable changes in the installable source: the skill's identity.
The folder and frontmatter name change from `excel-workflow-automation-builder`
to `build-workflow`, as those two names must match. The Markdown body, description,
all bundled references, plugin name/version, MCP configuration, icon, README,
license and other package files are unchanged. Existing maintainer checks bind
to the release skill identity and are deliberately not rewritten for this test.

Validate these source settings in the portal's source form without submitting
or saving a change to the existing tracked submission:

- Repository: `MOTIVS-PRODUCTS/motivs-claude-plugin`
- Plugin path: `plugins/motivs`
- Branch: `diagnostic/claude-skill-name-20261213`
- Action: Validate only. Do not select Submit for review or Publish, and do not
  switch the existing submission's tracked branch away from main.

If the portal does not allow this preview without changing the existing
submission, stop at the form. Do not create a duplicate submission to force it.

Interpret the exact returned commit and findings:

- The same red finding names `skills/build-workflow/SKILL.md`: changing this name
  did not resolve it; keep the release identity and investigate the body.
- The red finding disappears: the identity/path change affected the result,
  subject to comparing rule version, report stage and other findings. Review
  compatibility before proposing a real release with a renamed skill.
- Only schema warnings or a local CLI pass: this does not establish a result
  for the directory's AUTO_REFUSED check.

Record the report itself, not just a success banner. No directory submission,
appeal, platform/MCP request or ordinary automation run is part of this test.
