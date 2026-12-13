# In-Notebook Pipeline Definition

Use this reference when defining data contracts, rules, and transformations.

## Configuration Lives In The Notebook

Represent workflow behavior with Python objects inside the notebook:

- Constants for automation name, version, output folder, and supported file types.
- Python dictionaries and standard-library dataclasses for input contracts.
- Alias maps for column names.
- Lists of validation and reconciliation controls.
- Plain-language rule descriptions near the functions that implement them.
- A small `USER_DECISIONS` or `APPROVED_RULES` structure for confirmed decisions.

Do not create separate YAML, JSON, TOML, or config folders by default.

## Runtime Capabilities

At the top of the notebook, detect and display runtime capabilities:

- Required: `marimo`, `pandas`, `openpyxl`.
- Preferred optional from the documented hosted runner: `duckdb`, `pyarrow`.
- Workflow-specific optional from that runner: `xlsxwriter`, `numpy`. `python-calamine` belongs to the platform's read-only fallback and should not be added to automation runner requirements.
- Formula recalculation or macro execution requires an explicitly supported platform capability confirmed by actual validation feedback. Do not start applications on the assistant host or the employee's device; report unavailable capabilities as blockers when required by the workflow.

The notebook should continue with deterministic fallbacks when possible. If a missing optional dependency materially reduces validation or scalability, show a warning in the UI and record it in the audit log. Use only the hosted runner's supported dependencies; report unsupported requirements as blockers.

## Data Contracts

For each input dataset, define in the notebook:

- Business purpose.
- Required and optional fields.
- Accepted aliases.
- Types and parsing rules.
- Key fields and uniqueness rules.
- Nullable/default behavior.
- Sensitivity notes.
- Validation controls.

Never force ambiguous data into a role without confirmation.

Implement explicit plain-Python and pandas checks for required columns, key uniqueness, nullable behavior, type parsing and business constraints. Use only the documented hosted runner libraries; do not add a separate validation engine or helper package.

## Pipeline Shape

Define the pipeline as a short list or dictionary of stages in the notebook. Each stage should include a plain-language name, function, inputs, outputs, validations, exception behavior, and row-count/control reporting.

Use local helper functions for:

- File detection.
- Header detection.
- Column normalization and alias mapping.
- Type parsing.
- Cleaning/filtering/deduplication.
- Joins/lookups.
- Aggregation/pivoting/reshaping.
- Template population or report writing.
- Reconciliation and output validation.

Prefer obvious, boring functions over generic engines. A single clear function is better than a framework.

Use DuckDB when available for:

- Large CSV scans and row counts.
- Multi-file unions and reconciliations.
- SQL-style joins/lookups that need explicit matched/unmatched counts.
- Aggregations and control totals that can be expressed more clearly in SQL than pandas.

Keep DuckDB usage inside notebook helper functions. Use explicit connections within the isolated Motivs runtime, register DataFrames or query its supplied files, close connections, and avoid hidden persistent databases unless the user explicitly asks for one.

## Large Data

For large CSVs, prefer DuckDB when available, then `pandas.read_csv(..., chunksize=...)` when needed. Read only required columns where safe. For large Excel files, inspect workbook structure first and load only relevant sheets/ranges. Use only the protected source paths supplied by Motivs. If runner memory is insufficient, fail clearly and agree a bounded platform-side strategy; do not move sources into the assistant host or extend its environment.
