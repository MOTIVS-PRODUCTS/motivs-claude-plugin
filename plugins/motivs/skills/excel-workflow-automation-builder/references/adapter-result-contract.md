# Adapter and result contract

Keep the platform callable at top level:

```python
def run_automation(input_paths, output_dir, parameters):
    ...
```

The result below illustrates a report whose manifest declares `excel_report`.
Bind each output ID from the actual manifest to its real resulting path. Here
`report_path` is the actual artifact created, reopened and verified inside that supplied output directory.
Never substitute a literal example filename for a result that was not produced.

```python
{
    "status": "passed",
    "outputs": {"excel_report": report_path},
}
```

Other supported output kinds follow their current metadata-only build contract.
This example is source guidance; protected execution and validation stay in Motivs.
