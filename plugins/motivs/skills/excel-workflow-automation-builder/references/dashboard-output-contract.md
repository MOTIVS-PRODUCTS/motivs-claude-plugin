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
