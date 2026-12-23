"""Verify the directory presentation preserves the released contract examples."""

import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from directory_prose import present_contracts

BASELINE = json.loads((ROOT / 'tests/fixtures/contract-illustrations-0.11.0.json').read_text())
SKILL = ROOT / 'plugins/motivs/skills/excel-workflow-automation-builder'
BLOCK = re.compile(r'^```([^\n]*)\n(.*?)^```[ \t]*$', re.M | re.S)
TABLE = re.compile(
    r'^\| Property \| Setting in this structural illustration \|\n'
    r'\| --- \| --- \|\n((?:\| .*\|\n?)+)', re.M)


def expected_settings(obj, prefix=''):
    if isinstance(obj, dict) and obj:
        return {key: value for field, child in obj.items()
                for key, value in expected_settings(child, f'{prefix} → {field}' if prefix else field).items()}
    if isinstance(obj, list) and obj:
        return {key: value for index, child in enumerate(obj)
                for key, value in expected_settings(child, f'{prefix} → entry {index + 1}').items()}
    return {prefix: obj}


class DirectoryProseTests(unittest.TestCase):
    def test_every_json_example_preserves_all_literal_fields_and_array_order(self):
        total = 0
        for name, old in BASELINE.items():
            expected = [json.loads(body) for language, body in BLOCK.findall(old) if language == 'json']
            tables = TABLE.findall((SKILL / name).read_text())
            self.assertEqual(len(tables), len(expected), name)
            for table, example in zip(tables, expected):
                actual = {}
                for line in table.splitlines():
                    match = re.fullmatch(r'\| `([^`]+)` \| `(.*)` \|', line)
                    self.assertIsNotNone(match, (name, line))
                    path, value = match.groups()
                    self.assertNotIn(path, actual, name)
                    actual[path] = json.loads(value)
                # JSON serialization also distinguishes true/false from 1/0.
                self.assertEqual(json.dumps(actual, sort_keys=True),
                                 json.dumps(expected_settings(example), sort_keys=True), name)
                total += 1
        self.assertEqual(total, 19)

    def test_narrative_guards_outside_examples_remain_verbatim_and_in_order(self):
        for name, old in BASELINE.items():
            if name == 'references/dashboard-output-contract.md':
                old = old.replace('prepares one trusted **`dashboard.html`** and',
                                  'prepares one trusted **Dashboard HTML artifact** and')
                old = old.replace('Place this declaration under `ui.outputs`,',
                                  'Place this declaration in `outputs` within `ui`,')
            new = (SKILL / name).read_text()
            offset = 0
            previous_end = 0
            for block in BLOCK.finditer(old):
                paragraph = old[previous_end:block.start()]
                found = new.find(paragraph, offset)
                self.assertGreaterEqual(found, offset, name)
                offset = found + len(paragraph)
                previous_end = block.end()
            self.assertTrue(new.endswith(old[previous_end:]), name)

    def test_table_property_navigation_cannot_be_mistaken_for_a_hostname(self):
        for name in BASELINE:
            for table in TABLE.findall((SKILL / name).read_text()):
                for line in table.splitlines():
                    path = re.fullmatch(r'\| `([^`]+)` \| `(.*)` \|', line).group(1)
                    self.assertNotIn('.', path, name)
        dashboard = (SKILL / 'references/dashboard-output-contract.md').read_text()
        self.assertIn('in `outputs` within `ui`', dashboard)
        self.assertIn('one trusted **Dashboard HTML artifact**', dashboard)

    def test_reviewed_presentation_is_reproducible_and_idempotent(self):
        for name, old in BASELINE.items():
            expected = (SKILL / name).read_text()
            self.assertEqual(present_contracts(name, old), expected, name)
            self.assertEqual(present_contracts(name, expected), expected, name)

    def test_unknown_programs_or_changed_adapter_require_review(self):
        cases = [
            ('references/new.md', '```sh\ncommand example\n```'),
            ('references/adapter-result-contract.md', '```python\nprint("changed adapter")\n```'),
            ('references/new.md', '~~~json\n{}\n~~~'),
        ]
        for name, body in cases:
            with self.subTest(name=name, body=body):
                with self.assertRaises(ValueError):
                    present_contracts(name, body)


if __name__ == '__main__':
    unittest.main()
