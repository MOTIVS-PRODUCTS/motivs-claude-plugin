# Platform UI Contract

Use this reference when defining the employee-visible behavior of a Motivs automation. Motivs Platform owns the interface. The generated notebook owns backend logic, validation evidence, and output metadata.

## Ownership Boundary

The automation must provide:

- `manifest.json` definitions for inputs, parameters, actions, steps, and outputs.
- A top-level `run_automation(input_paths, output_dir, parameters)` adapter.
- Plain-language status, warnings, validation facts, and output metadata.
- Technical diagnostics suitable for the platform's Show work area.

The automation must not provide:

- Custom employee-facing Marimo layouts.
- Custom CSS or workflow-specific frontend shells.
- Local upload widgets, local filesystem selectors, or desktop paths.
- A replacement navigation, tab system, results page, or result-retrieval experience.

## Default Information Architecture

The platform should render every automation with the same sequence:

1. Automation name, short purpose, version, and current status.
2. Compact workflow steps such as `Add files`, `Check files`, `Review issues`, `Create output`, and `Receive results`.
3. Employee inputs and parameters generated from the manifest.
4. A primary action using business language such as `Generate report` or `Build reconciliation`.
5. Readiness and validation status with the exact next action.
6. Results with prominent authenticated retrieval actions.
7. Show work with profiles, rules, checks, logs, and maintainer diagnostics.

Do not turn this into a landing page, decorative dashboard, or raw notebook. Routine users need a controlled work surface for repeated execution.

## Manifest Requirements

- Use `ui.mode = "platform-rendered"`.
- Keep labels concise and business-friendly.
- Declare accepted file extensions, multiplicity, and required state for every file input.
- Use explicit parameter types and defaults.
- Expose one clear primary run action unless the workflow genuinely has separate operations.
- Declare every expected retrievable output with a stable ID, label, and file type.
- Keep internal paths, object keys, dependency details, and tracebacks out of employee-visible fields.

## The Layout of the Finished Report

Each entry in `expected_output_blueprints` carries a `layout`: the shape Motivs compares the generated report against. Build to it rather than guessing, because validation checks formatting as well as values, and the protected example itself is never visible.

For a workbook, each sheet states:

| Field | Meaning |
|---|---|
| `header_row`, `data_start_row` | which row holds the column names, and where records begin |
| `dimensions` | rows and columns the finished example occupies |
| `columns[]` | `position`, `letter`, `name`, `number_format`, and `width` where one is set |
| `merged_ranges`, `freeze_panes` | merged areas and the frozen pane, as refs |
| `header_style` | bold, italic, size, fill pattern, alignment, and whether the whole header row shares one style |
| `rows_above_header[]` | one entry per row above the table |
| `record_count` | rows of data in the example |

A CSV layout carries `columns[]` and `row_count`.

`rows_above_header` describes a preamble without quoting it: `occupied_cells`, `merged_ranges`, `first_occupied_column`, `content_kind` (`text` or `value`) and `style`. That tells you a title belongs in row 1, merged across the table, bold at 14pt — and you write the wording yourself from the task. The text is withheld deliberately: a report title routinely carries the customer's own name, and disclosing it would put source content in the agent's hands.

Reproduce a preamble row by count and position. When it holds more than one occupied cell, `occupied_columns` lists the letter of every one — a row with `occupied_cells: 2` at `["A", "B"]` is a caption cell in A and a value cell in B, and writing only B leaves a missing cell that validation charges to the sheet. The row-level `style` is the first occupied cell's; when the cells differ in style, `columns` carries a per-cell `{letter, style}` list, the same shape `header_style` uses.

When `described` is `false`, the example is a format Motivs cannot describe. Say so in your report rather than inventing a layout.

## Declaring What the Result Means

Declare `verification.grain` at the top level of the manifest, next to `ui`. State it
from the task description, **before writing the automation code**. It is what the
platform checks the finished result against, so deriving it from a finished output
would check the code against itself.

| Property | Setting in this structural illustration |
| --- | --- |
| `verification → grain → columns → entry 1` | `"product"` |
| `verification → grain → columns → entry 2` | `"month"` |
| `verification → grain → phrase` | `"product and month"` |

- `columns` names the result columns whose combination must not repeat. A join that
  multiplied rows, or an aggregation that lost groups, is caught here and nowhere else.
- `phrase` is a noun phrase naming what one result row stands for. It is printed to the
  person reading the result as "Each *product and month* appears exactly once", so write
  it to fit that sentence. English only.

Pick the grain from what the report is about:

| Automation | Grain columns |
|---|---|
| sales summary by product per month | product, month |
| list of active customers | customer id |
| payroll per employee for a period | employee id |
| stock levels per warehouse on a date | warehouse, item, date |
| pass-through export of payments | payment id |

When duplicates are legitimate, for example concatenating two files without
aggregating, omit `verification` entirely. The result then gets the standard frame
report, capped at yellow: identifiers and coverage are still traced, duplicates and
arithmetic are not. Never invent a grain to make the check appear.

### A result of several sheets

A bare `grain` describes a result of one table. When the automation writes a workbook
of several sheets, each sheet stands for something different and declares its own
grain under `verification.sheets`:

| Property | Setting in this structural illustration |
| --- | --- |
| `verification → sheets → entry 1 → name` | `"Top 10"` |
| `verification → sheets → entry 1 → grain → columns → entry 1` | `"item"` |
| `verification → sheets → entry 1 → grain → phrase` | `"product"` |
| `verification → sheets → entry 2 → name` | `"Daily trend"` |
| `verification → sheets → entry 2 → grain → columns → entry 1` | `"date"` |
| `verification → sheets → entry 2 → grain → phrase` | `"day"` |

- `name` must match the worksheet title exactly, including case and spacing.
- Declare **every** sheet the automation writes. A sheet nobody declared is reported
  as unchecked and holds the verdict below green, because checking four sheets of five
  and calling the result verified is the one answer this must never give.
- A sheet that genuinely has no row grain, a chart sheet or a heat map, has nothing to
  declare. Leave it out and accept the lower verdict rather than inventing a grain for
  it.

Use `sheets` or a bare `grain`, never both. A bare grain against a workbook of several
sheets matches nothing and the result is reported as not checked.

### When the report renames the identifier

Tracing works by column name: the identifier in the result must exist in the input
under the same name. A report often speaks the reader's language while the export
speaks the vendor's, so the grain can declare where a renamed identifier comes from:

| Property | Setting in this structural illustration |
| --- | --- |
| `grain → columns → entry 1` | `"Позиция"` |
| `grain → phrase` | `"inventory item"` |
| `grain → sources → Позиция` | `"Item name"` |

Each `sources` key must be one of the grain columns; the value is the input column it
is traced from. Columns without an entry trace by their own name, as before. Declare a
source only for a genuine rename of the same identifier, never to point one entity at
a different one.

The declaration is refused at upload if `columns` is empty, repeats a name, or `phrase`
is missing, and no automation version is created.

### Declaring arithmetic

A grain says a result has the right shape. It says nothing about whether the numbers
in it were added up correctly, which is why a result with only a grain is reported as
`Shape only` and never reaches green. A reconciliation is what carries a verdict to
green: the platform recomputes the measure from the input itself and compares.

| Property | Setting in this structural illustration |
| --- | --- |
| `verification → grain → columns → entry 1` | `"Category"` |
| `verification → grain → phrase` | `"product category"` |
| `verification → reconciliations → entry 1 → measure` | `"Net Sales"` |
| `verification → reconciliations → entry 1 → equals` | `"net_sales"` |
| `verification → reconciliations → entry 1 → columns → net_sales` | `"Net Sales"` |
| `verification → reconciliations → entry 1 → phrase` | `"net sales recomputed from the line entries"` |
| `verification → reconciliations → entry 1 → tolerance` | `0.05` |

- `measure` is the **result** column whose values are summed. Write it exactly as the
  result spells it, spaces and all.
- `equals` is an expression computed over every **input** row. Columns, numbers, `+`,
  `-`, `*` and a leading minus, nothing else. No function calls, no conditionals: a
  richer language would put you back to writing the code the check is meant to check.
- `columns` maps each name in the expression to the input column it stands for. The
  expression is parsed as Python, so a column named `Net Sales` cannot be written in
  one — the alias bridges that. Real column names are untouched everywhere else.
- `phrase` is printed next to the numbers: "*net sales recomputed from the line
  entries*: 17.95, recomputed 17.95, difference 0". English only.
- `tolerance` is an absolute amount, defaulting to 0.01. Money summed over thousands of
  rows rounds; see `references/verification-catalogue.md` for what to use per form.

Both routes have to reach the same number. The first is the sum of `measure` over the
result; the second is `equals` evaluated over the input by the platform, never by your
code. A check whose columns are missing from the run's file is reported as a blind
spot rather than silently skipped.

In a workbook, a sheet declares its own checks beside its own grain:

| Property | Setting in this structural illustration |
| --- | --- |
| `name` | `"Summary"` |
| `grain → columns → entry 1` | `"Category"` |
| `grain → phrase` | `"product category"` |
| `reconciliations → entry 1 → measure` | `"Net Sales"` |
| `reconciliations → entry 1 → equals` | `"net_sales"` |
| `reconciliations → entry 1 → columns → net_sales` | `"Net Sales"` |
| `reconciliations → entry 1 → phrase` | `"net sales recomputed from the line entries"` |

### When the report splits a flow into parts

A sales report keeps refunds in their own column. Summing the sales column alone comes
up short by exactly the refunds, and the certificate reports that as a difference the
automation never made. The expression deliberately has no conditionals, so it cannot
say "rows that are not refunds" — it does not need to, because the report already
separated the parts and the check can add them back:

| Property | Setting in this structural illustration |
| --- | --- |
| `measure` | `"Net Sales"` |
| `measure_parts → entry 1` | `"Net Sales"` |
| `measure_parts → entry 2` | `"Refund Amount"` |
| `equals` | `"net_sales"` |
| `columns → net_sales` | `"Net Sales"` |
| `phrase` | `"sales and refunds together check out against the line entries"` |

`measure_parts` lists **result** columns that add up to the whole. Not an expression:
you name the columns the report divided the flow into, and the platform builds the sum.
Leaving a part out still fails, by exactly what was left out.

### Confirmed missing identities and exact duplicates

When the customer confirms that a missing transaction ID must be excluded, an exact
duplicate counted once, and conflicting details under one ID must stop the run,
commit those decisions to the build brief before changing verification. Set
`schema_version` within `verification` to `record-identity-v1`, then add `input_policy` to
each affected reconciliation (including the summary card). The platform recomputes
the selected records independently; it does not trust a notebook's excluded total.

| Property | Setting in this structural illustration |
| --- | --- |
| `measure` | `"Receipts"` |
| `equals` | `"qty"` |
| `columns → qty` | `"Quantity"` |
| `phrase` | `"receipts recomputed from accepted receiving records"` |
| `input_policy → kind` | `"unique_records"` |
| `input_policy → key` | `"Receipt ID"` |
| `input_policy → details → SKU` | `"text"` |
| `input_policy → details → Putaway Location` | `"text"` |
| `input_policy → details → Quantity` | `"number"` |
| `input_policy → details → Received At` | `"datetime"` |
| `input_policy → details → Status` | `"text"` |
| `input_policy → missing_key` | `"exclude_with_count"` |
| `input_policy → duplicates` | `"count_once"` |
| `input_policy → conflicts` | `"stop"` |

- Declare every business field that makes two transactions different, including
  every source measure column. Never omit a conflicting field to pass a check.
- Keys ignore surrounding spaces and case. Text details ignore surrounding spaces
  but retain case. Numbers compare by value without rounding identity digits.
  `datetime` retains time and normalizes explicit time zones; it never equates a
  naive timestamp with a zoned one. `date` accepts an ISO calendar date, not a
  timestamp whose time would silently be discarded.
- A source row carrying any measure column must carry all declared policy fields.
  Partially matching/ambiguous sources or unreadable typed details are questioned,
  never silently filtered out. Unrelated tables are counted separately.
- Only these three identity decisions are supported. There is no arbitrary filter,
  join or keep-first-on-conflict option. A wrong accepted total still fails.
- Identity verification has a shared work budget across all sheets and output
  files. An exceeded budget is reported as questioned, never as a partial pass.
- Counts and outcomes may reach the agent; source IDs, values and exact totals stay
  inside Motivs. The policy changes the verification identity and requires a new
  contract-bound immutable candidate. Older declarations keep their old semantics.
- This verifies arithmetic over accepted records, not whether the report displays
  every excluded line. Check Exceptions separately. Other exclusions, such as a
  location lookup, need their own supported check and must not be hidden here.

### A sheet of totals rather than rows

A summary sheet is usually a card: one line per metric, the name on the left and the
number on the right. It is not a table and has no grain, so read as one it yields a
header made of the first metric and its value — which names nothing and can be checked
against nothing. Declare it for what it is:

| Property | Setting in this structural illustration |
| --- | --- |
| `name` | `"Summary"` |
| `shape` | `"card"` |
| `reconciliations → entry 1 → measure` | `"Net Sales"` |
| `reconciliations → entry 1 → measure_parts → entry 1` | `"Net Sales"` |
| `reconciliations → entry 1 → measure_parts → entry 2` | `"Refund amount"` |
| `reconciliations → entry 1 → equals` | `"net_sales"` |
| `reconciliations → entry 1 → columns → net_sales` | `"Net Sales"` |
| `reconciliations → entry 1 → phrase` | `"the reported totals together match every line entry"` |

- A card declares no `grain`: it holds one row, so uniqueness says nothing.
- A card must declare at least one check. Without one it is held to nothing, and that
  is refused at upload.
- The metric names on the left become the column names. Write them exactly as the sheet
  spells them, including case: `Refund amount` and `Refund Amount` are different names.
- Reading stops where the card does. A small table below the metrics is reported as
  unchecked rather than folded in, and the certificate says so.

Everything else stays a `table`, which is the default and needs no `shape`.

**Write values, not formulas, into any column a check measures.** A formula written by
a library carries no computed value beside it, so the platform reads the cell as empty
while a spreadsheet shows a number. Rather than report a difference your automation
never made, the check stands down and the certificate says the arithmetic was not
checked. Formulas elsewhere in the workbook are fine.

Declare a check only when it is genuinely true of the task. Never weaken a tolerance
until a wrong result passes: a green verdict that was bought is worse than a yellow
one that was honest.

## Run and Readiness States

The backend result must let the platform distinguish:

- Waiting for required files.
- Ready to run.
- Running checks.
- Creating output.
- Passed with retrievable results.
- Passed with warnings.
- Failed with a user-correctable issue.
- Failed with maintainer intervention required.

Return stable status values and structured facts rather than asking the platform to parse prose.

Useful facts include files received, rows detected, rows written, issues found, checks passed, warnings, formula recalculation state, output hashes, and output IDs.

For planning, prediction, scenario, or decision workflows, keep analytical methods internal. The main result may add one outcome sentence, feasibility or suitability state, the next action, and material warnings. Never add an employee-facing method selector. Put method family, baseline, sensitivity, and diagnostic bands in Show work.

## Results and Result Retrieval

After success, the employee-facing result should show:

- Output filename and type.
- Creation time.
- Rows or records processed when meaningful.
- Required checks passed and warnings remaining.
- Formula recalculation status when Excel formulas exist.
- One obvious retrieval action per declared output.

Return output paths only in the structured `outputs` map used by the platform. The platform must convert them into authenticated retrievals. Never present a local path, container path, storage key, or presigned URL as the primary result text.

## Show Work

The Show work area should make the automation inspectable without overwhelming routine users. Supply structured evidence for:

- Input file classification and bounded profiles.
- Confirmed and inferred business rules.
- Schema, type, key, duplicate, and join checks.
- Reconciliation controls and tolerances.
- Workbook preservation and formula findings.
- Stage logs and elapsed times.
- Output verification and hashes.
- Warnings, unsupported features, and maintenance notes.

Code snippets may be shown when they help an engineer repair the workflow, but the main result must remain outcome-focused.

## Error Contract

Return plain-language errors with a stable error code and structured details. Explain what the user can do next.

Examples:

- Missing column: name the required field and likely source aliases.
- Type mismatch: summarize the values or rows that could not be parsed.
- Workbook failure: identify password protection, corruption, encryption, or an unsupported feature.
- Reconciliation failure: name the failed control, expected value, actual value, and difference.
- Dependency limitation: identify the missing capability and whether the platform runner can supply it.

Keep raw tracebacks and internal exception text in maintainer diagnostics only.

## Visual and Workflow QA

Platform UI changes must be checked at desktop and mobile widths. Reject a release if controls overlap, labels fragment, result retrieval actions are hard to find, long filenames break layout, developer noise dominates the page, or empty space hides the next action.

Automation validation must confirm that its manifest renders with the standard platform shell and that every declared input, action, and output maps to real backend behavior.

<!-- Begin bundled reference: Dashboard output: one shared production build workflow -->
# Dashboard output: one shared production build workflow

This reference applies only to a resource explicitly classified `dashboard` by
the owning Motivs workspace. It is an output adapter for the existing build,
update, validation and repair workflow, not another skill or application mode.
It replaces workbook-specific output examples/generation/reopening steps only.
All privacy, brief, source-version, permission, candidate and pin rules remain.

## Read the current server contract first

1. Confirm the configured Motivs connection, workspace and current rights. Find the
   exact resource by name and check `feature_kind` within `automation`; optional kind
   filters help distinguish otherwise identical names. Never infer kind from a
   filename, an old output or a user-supplied code comment.
2. Read `get_automation_build_context`. Require
   `schema_version = workflow-build-v1` within `workflow_build`, `feature_kind = dashboard`,
   `available = true`, and the current `dashboard-v1` output capability. Missing,
   unknown or unavailable metadata is a blocker for Dashboard builds. Do not
   substitute generic HTML, Excel, another connection or a local application.
3. Use its current `output_contract`: supported types/properties/limits come from
   the runtime registry, not assumptions in this document. Commit the material
   outcome/rules and accepted field/region selections before writing code.
4. An existing Automation resource retains its file/workbook path. Changing an
   output declaration cannot move it to Dashboards. A new Dashboard needs a
   separate classified resource, normally created by protected intake in Motivs.
   Do not create a replacement merely because a search is ambiguous.

No source rows, cells, observed categories, private chart points or result HTML
are needed in the assistant. Do not retrieve protected inputs/results, ask for
them in chat, or reconstruct them from diagnostics. Labels/rules must come from
the approved contract, never from extracting a prior result. No local helper is
required; exact-candidate checks run through Motivs.

## Manifest and private runtime result

Keep the current self-contained Python runtime adapter and platform-rendered UI.
Use the declared private normalized input regions and `source_contract_ids` from
the committed contract. CSV and Excel are inputs; Dashboard is the result type.
The platform owns its style, fonts, charts and browser controls. Do not generate
HTML/CSS/JavaScript, a React application, a CDN/import, credentials, telemetry,
remote data sources or arbitrary executable UI through the manifest.

Declare exactly one required Dashboard output. The following is a **synthetic
structural example**, not customer data, a full manifest or a business rule:

| Property | Setting in this structural illustration |
| --- | --- |
| `id` | `"dashboard"` |
| `label` | `"Dashboard"` |
| `type` | `"dashboard"` |
| `schema_version` | `"dashboard-v1"` |
| `required` | `true` |
| `structure → schema_version` | `"dashboard-structure-v1"` |
| `structure → title` | `"Sales overview"` |
| `structure → description` | `"Approved outcome description"` |
| `structure → fields → entry 1 → id` | `"category"` |
| `structure → fields → entry 1 → label` | `"Category"` |
| `structure → fields → entry 1 → type` | `"text"` |
| `structure → fields → entry 2 → id` | `"net"` |
| `structure → fields → entry 2 → label` | `"Net sales"` |
| `structure → fields → entry 2 → type` | `"money"` |
| `structure → fields → entry 2 → currency` | `"EUR"` |
| `structure → fields → entry 2 → scale` | `2` |
| `structure → filters` | `[]` |
| `structure → blocks → entry 1 → id` | `"net_total"` |
| `structure → blocks → entry 1 → title` | `"Net sales"` |
| `structure → blocks → entry 1 → type` | `"metric"` |
| `structure → blocks → entry 1 → width` | `4` |
| `structure → blocks → entry 1 → measure → operation` | `"sum"` |
| `structure → blocks → entry 1 → measure → field` | `"net"` |
| `structure → blocks → entry 2 → id` | `"by_category"` |
| `structure → blocks → entry 2 → title` | `"By category"` |
| `structure → blocks → entry 2 → type` | `"columns"` |
| `structure → blocks → entry 2 → width` | `8` |
| `structure → blocks → entry 2 → group_by` | `"category"` |
| `structure → blocks → entry 2 → measure → operation` | `"sum"` |
| `structure → blocks → entry 2 → measure → field` | `"net"` |
| `structure → blocks → entry 3 → id` | `"detail"` |
| `structure → blocks → entry 3 → title` | `"Detail"` |
| `structure → blocks → entry 3 → type` | `"table"` |
| `structure → blocks → entry 3 → width` | `12` |
| `structure → blocks → entry 3 → columns → entry 1` | `"category"` |
| `structure → blocks → entry 3 → columns → entry 2` | `"net"` |

Place this declaration in `outputs` within `ui`, replacing labels, units and field
mapping with approved metadata. Keep the existing required inputs/actions and
quality declarations; this example alone is not a runnable workflow. Structure
has no `rows`, observed filter options, examples or cached result values.

During a run **inside Motivs**, transform the protected inputs according to the
confirmed rules. Write exactly one regular UTF-8 JSON file inside `output_dir`.
Its document has the same structure with `schema_version = dashboard-v1` and a
`rows` array computed from those inputs. Every row has exactly the declared field
IDs. Do not publish this JSON or create additional output files. Do not return
private rows, amounts, categories or series in the adapter's run summary.

The runtime validates/binds it, prepares one trusted **Dashboard HTML artifact** and
uses the existing private delivery and verification path. Return `status=passed`
only after your input/business/self-checks pass; platform preparation/source
verification may still reject the run. Never report that a file or certificate
passed before the protected platform run reaches its actual terminal state.

Fields are `text`, ISO calendar `date`, `integer`, or `money`. Integer/money
cells are actual JSON integers, not booleans, decimal strings, floats or nulls.
Money needs an explicit currency and scale 0–4; store exact minor units and use
Decimal or integer conversion inside Motivs. Every row has all declared fields.
Reject invalid/overflow values under confirmed rules; never silently coerce,
truncate, sample or drop data to fit a chart. Control exported rows/columns
before writing JSON: retrieved HTML includes that dataset, and filters are not
redaction.

## Components and constraints

Use the server's `components` descriptors. All 20 approved charts are available,
plus `metric` and `table`. Every block has unique stable `id`, `type`, approved
`title`, and grid `width` (currently 3, 4, 6, 8 or 12). Field/series IDs use stable
lowercase identifiers. Labels are presentation; IDs bind verification.

| Types | Required properties beyond common block properties |
| --- | --- |
| `metric` | `measure` |
| `table` | distinct declared field IDs in `columns` |
| `columns`, `bars`, `pie`, `donut`, `half_donut` | `group_by`, `measure` |
| `line`, `area` | date `group_by`, `measure` |
| `grouped_columns`, `stacked_columns`, `percent_stacked`, `multi_line`, `stacked_area`, `combo` | `group_by`, `measures`; each series has `id`, `label`, `measure` |
| `histogram` | numeric `value_field`, `bins` |
| `scatter` | numeric `x_field`, `y_field`; optional `label_field` |
| `bubble` | scatter properties plus numeric nonnegative `size_field` |
| `heatmap` | distinct `row_field`, `column_field`, `measure` |
| `waterfall`, `funnel` | `group_by`, `measure`, complete distinct `order` |
| `comparison` | `measure`, date `date_field`, `current`, `previous`, `percent_policy` |

Measures are `{"operation":"sum","field":"net"}` or
`{"operation":"count"}` (no field). Multi-series has 2–6 distinct compatible sum
fields with matching type/currency/scale; `combo` has exactly two. Calendar
multi-series requires date groups. Do not invent conversions or a dual-axis unit.

Histogram bins are 2–21 strictly increasing equal-width integer edges in the
field's units, covering every included row. Stage order covers every included
group; waterfall adds its closing total once. Funnel is an ordered measure, not
proof of cohort conversion. Pie/ring components require a positive whole; do not
fabricate slices for zero/negative inputs. Matrices retain missing combinations
as missing, not calculated zeros. Comparison periods are inclusive `from`/`to`
ISO dates, previous before current with no overlap;
`percent_policy = positive_previous`. No percentage for a nonpositive baseline.

The server names data-derived `private_runtime_properties`: bins, stage order,
and concrete comparison periods. Compute these privately in the runtime under
confirmed business rules. If the structure schema requires a scaffold, use a
clearly documented public structural placeholder; do not pretend it is observed
data or a confirmed business period. The runtime validates these parameters;
they do not enter the stable structural preview/binding. Never copy them from
execution output into the assistant/manifest as private observed metadata.

Current bounds are 4 MiB JSON, 10,000 rows, 32 fields, 200,000 cells, 24 blocks,
8 filters, 200 groups, 1,000 point observations and 12×12 matrix dimensions.
Every numeric field's combined absolute values, including shared-axis sums,
must fit the server's safe-integer budget. Larger tasks need an explicitly
approved aggregation/export population, not hidden clipping or sampling.

Set `filters: []` for new Dashboard structures and runtime documents. The client
shows the title, description, blocks and Save copy. All blocks use all exported
rows; no global filters or click-to-filter actions are presented. Existing filter
declarations remain schema-compatible, but the current viewer ignores them and
saved filter selections. Sorting, block movement/resizing and Save copy remain
local and work offline. The platform structural preview shows blocks only;
it does not repeat the title, description or filter controls.

## Independent checks, protected validation and handoff

Declare checks before producing the result. Verification table names are block
IDs, columns are field IDs, and money is decoded to decimal units by the trusted
reader. Cards use `shape=card`; grouped/table blocks use their real supported
grain. Use current verification references for supported reconciliations.
Counts normalize as `_count` but are not automatically a supported count check.
Do not invent predicates or remove a declaration to get a green certificate.

Representation validity and correct source totals are separate. A nice chart,
the schema, self-checks or a source-only success do not prove every grouping,
distribution, exclusion, period rule or requirement. Runtime checks use all
exported rows, not a local viewer's filtered/sorted state.

Dashboard protected validation currently needs source examples **without a
finished-report example**. A supplied finished Excel/CSV report is explicitly
unsupported for this oracle; do not skip it, remove it or claim a comparison
passed. Resolve that blocker with the user. Without such an example, comparison
is honestly `not_provided`; report independent source checks and remaining gaps.

Upload one contract-bound candidate with the exact source version and change
summary, validate that exact candidate through Motivs and poll to terminal.
Report its URL/version, contract, run, certificate, measured checks and gaps,
separately from the unchanged working pin. Never start an ordinary run or change
a pin just to finish a build. Use existing repair tools for a failed version;
do not retrieve protected HTML/JSON to debug it in the assistant.

Existing delivery/task rules apply: successful ready-result ordinary delivery
costs one task; rejected/failed runs do not. Certificate color is not the billing
criterion. Another permitted retrieval, local sorting, moving, resizing and Save copy are not new runs.
Do not claim billing or device/offline acceptance without actual evidence.
<!-- End bundled reference: Dashboard output: one shared production build workflow -->

<!-- Begin bundled reference: Adapter and result contract -->
# Adapter and result contract

Keep the platform callable at top level:

Define a top-level function named `run_automation`. Its three parameters,
in order, are `input_paths`, `output_dir`, and `parameters`. Implement the
confirmed workflow inside that callable; protected execution stays in Motivs.

The result below illustrates a report whose manifest declares `excel_report`.
Bind each output ID from the actual manifest to its real resulting path. Here
`report_path` is the actual artifact created, reopened and verified inside that supplied output directory.
Never substitute a literal example filename for a result that was not produced.

Return a result mapping with `status` set to `passed` only after the
required checks succeed. Its `outputs` mapping binds the declared
`excel_report` ID to the actual verified path held in `report_path`,
not to a literal example filename or the text of that variable name.

Other supported output kinds follow their current metadata-only build contract.
This example is source guidance; protected execution and validation stay in Motivs.
<!-- End bundled reference: Adapter and result contract -->
