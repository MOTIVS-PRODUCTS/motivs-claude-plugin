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
