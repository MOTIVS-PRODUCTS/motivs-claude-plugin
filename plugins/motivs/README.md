# Motivs

Motivs is the product and company brand of MOTIVS OÜ, the publisher behind
[motivs.ai](https://motivs.ai).

Motivs builds and validates recurring Excel and CSV reports and offline dashboards in Motivs Platform.
Describe the business outcome, confirm its rules, and validate an automation version
against protected examples uploaded directly to Motivs. Run it and receive its
reports in the platform.

## Availability

Add Motivs through Claude's normal plugin controls. Each package version follows Anthropic review and publication.
Availability in Claude chat and Cowork follows the version currently published
for the existing Motivs listing.

## Connect and build

1. Sign in to Motivs and select the intended workspace. Create a draft and upload
   protected examples in Motivs, not into the assistant conversation.
2. Authorize the production MCP connection through OAuth. Ask for
   `connection_status` to confirm the workspace, role, and scopes without displaying
   account emails or credentials. A browser workspace switch does not rebind an
   existing OAuth connection; authorize a new connection for another workspace.
3. Ask to build or repair the draft by its exact name. Confirm the business rules,
   output, and acceptance checks before building.
4. The skill reads approved metadata, submits code and a manifest, then validates
   the exact returned candidate version inside Motivs. Failures are repaired as
   new immutable candidates using structured feedback.
5. In collaboration workspaces, passing validation does not change the working
   version. A user with current `access.can_pin` (the automation owner or workspace
   Owner) must explicitly select it in Motivs. Ordinary editing access is not enough.
6. Open the returned Motivs URL to run the automation and receive the report.

## Reports and dashboards

Existing automations appear as Reports and keep their identities, folders,
permissions and working versions. A Dashboard is a separately classified workflow.
The same skill builds, validates and repairs both kinds using the current server
contract. Dashboard output uses the current all-exported-rows viewer; a new
Dashboard does not promise interactive filter controls.

## Example requests

Create the named draft and add its examples in Motivs before using a build request.
For repair, provide the exact failed run and selected source version through the
normal workflow. These prompts illustrate supported tasks; live acceptance for a
reviewer account must be recorded separately.

- "Build the draft named Monthly sales demo. Summarize net sales by category and day, keep refunds with their original signs, and create the Excel report using the protected layout. Report the checks and any verification gaps."
- "Build the draft named Inventory reconciliation demo. Reconcile the location template, inventory master and receiving log already added in Motivs. Create the summary, location detail and exception report; ask about unresolved matching rules."
- "Build the Dashboard draft named Sales overview from its prepared contract. Use only its supported current charts and preserve the protected-data boundary."
- "Repair the selected source version of Monthly sales demo using the exact failed validation run I provide. Preserve the confirmed business rules and current working pin. Validate a new candidate and explain what changed."

## Access and data handling

The single remote MCP server uses Streamable HTTP at
[the declared Motivs endpoint](https://mcp.motivs.ai/mcp). No development or drill endpoint is configured. OAuth
scopes limit the connection; current workspace membership and per-resource
capabilities decide which actions are allowed. Shared automations may be available
when the current user has the required rights. A missing result does not prove
that an automation was deleted.

Active Members can create root folders and automations. Creation in a selected
folder requires that folder's creation capability. Workspace Owner administration
does not grant access to another person's protected run inputs or outputs.

Protected source rows, cell values, raw run logs, and finished reports stay in
Motivs. The assistant receives approved structure, user-authored rules, code, and
structured validation feedback. Names, field labels, instructions, and code can
still contain personal information: do not put secrets or protected values in
those fields or directly into the conversation. See the privacy policy below for
service data handling and provider responsibilities.

If a password reset or revoked authorization requires sign-in again, use the
client's reconnect action. If that client action fails, remove the stale
connector and authorize a new production connection through the normal settings.
Confirm its workspace and current permissions before continuing. Do not paste
passwords or tokens into chat.

## Package contents

- One instruction-only skill, `excel-workflow-automation-builder`, and its Markdown references.
- A product icon and the proprietary license.
- JSON metadata and the production remote MCP configuration.

There are no bundled executable files, Python helpers, hooks, slash commands,
agents, local MCP servers, host setup utilities, or background processes.
The skill authors one self-contained automation source and manifest, uploads them
through Motivs MCP, then uses protected isolated validation inside Motivs. It does
not fetch omitted helpers or execute automation code in the assistant host.

Python dependencies belong to the hosted automation, not to this plugin package.
The platform validates them against its supported runner environment. Source and
cell values stay in Motivs throughout execution and report checking.

## Package version

The plugin manifest declares the current package version. Release notes are included with the package.
Maintainer checks and the directory-review process are separate from routine use.

## Links and license

- [Product](https://motivs.ai)
- [Support](https://motivs.ai/support)
- [Privacy](https://motivs.ai/privacy)
- [Terms](https://motivs.ai/terms)
- The package includes the proprietary Motivs plugin license; it is not an open-source license.
