"""Present contract examples as ordinary documentation, without executable snippets.

This changes presentation only. JSON properties and literal values remain visible
in tables; it neither hides instructions nor removes the declared remote service.
Only the reviewed example languages are supported. New formats require review.
This module is maintainer tooling and is never part of the installed plugin.
"""

import json
import re

FENCE = re.compile(r'^```([^\n]*)\n(.*?)^```[ \t]*$', re.M | re.S)

PYTHON_PROSE = {
    'def run_automation(input_paths, output_dir, parameters):\n    ...': (
        'Define a top-level function named `run_automation`. Its three parameters,\n'
        'in order, are `input_paths`, `output_dir`, and `parameters`. Implement the\n'
        'confirmed workflow inside that callable; protected execution stays in Motivs.'
    ),
    '{\n    "status": "passed",\n    "outputs": {"excel_report": report_path},\n}': (
        'Return a result mapping with `status` set to `passed` only after the\n'
        'required checks succeed. Its `outputs` mapping binds the declared\n'
        '`excel_report` ID to the actual verified path held in `report_path`,\n'
        'not to a literal example filename or the text of that variable name.'
    ),
}

DASHBOARD_PROSE = (
    ('prepares one trusted **`dashboard.html`** and',
     'prepares one trusted **Dashboard HTML artifact** and'),
    ('Place this declaration under `ui.outputs`,',
     'Place this declaration in `outputs` within `ui`,'),
)


def properties(value, path=''):
    """List literal leaf settings with explicit object paths and array order."""
    if isinstance(value, dict) and value:
        for key, child in value.items():
            yield from properties(child, f'{path} → {key}' if path else key)
    elif isinstance(value, list) and value:
        for index, child in enumerate(value):
            yield from properties(child, f'{path} → entry {index + 1}')
    else:
        yield path, value


def contract_table(value):
    lines = [
        '| Property | Setting in this structural illustration |',
        '| --- | --- |',
    ]
    for path, literal in properties(value):
        if not path or any(char in path for char in '|`\n\r'):
            raise ValueError('Unsupported property path; review the new contract example')
        setting = json.dumps(literal, ensure_ascii=False)
        if any(char in setting for char in '|`\n\r'):
            raise ValueError('Unsupported table value; review the new contract example')
        lines.append(f'| `{path}` | `{setting}` |')
    return '\n'.join(lines)


def present_contracts(name, text):
    if name == 'references/dashboard-output-contract.md':
        for before, after in DASHBOARD_PROSE:
            if text.count(before) == 1:
                text = text.replace(before, after, 1)
            elif text.count(after) != 1:
                raise ValueError('Dashboard artifact guidance changed; review its presentation')

    def replace(match):
        language, body = match.groups()
        if language == 'json':
            value = json.loads(body)
            if not isinstance(value, dict):
                raise ValueError(f'Expected an object contract example: {name}')
            return contract_table(value)
        if language == 'python' and name == 'references/adapter-result-contract.md':
            try:
                return PYTHON_PROSE[body.strip()]
            except KeyError as error:
                raise ValueError('Adapter example changed; review its prose contract') from error
        if language == 'text' and name == 'references/workflow-discovery.md' and body.strip() == 'Proposed rule - needs confirmation':
            return '> Proposed rule - needs confirmation'
        raise ValueError(f'Unreviewed example language in {name}: {language}')

    result = FENCE.sub(replace, text)
    if '```' in result or '~~~' in result:
        raise ValueError(f'Unreviewed code fence in {name}')
    return result
