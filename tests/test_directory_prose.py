"""Verify the directory presentation preserves the released contract examples."""

import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from directory_prose import present_contracts, REFERENCE_GUIDE, REFERENCE_TITLES
from bundled_references import CONSOLIDATED, assemble, read_reference
from directory_addresses import address_additions, address_tokens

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
            tables = TABLE.findall(read_reference(SKILL, name))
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
            old = old.replace('`workflow_build.schema_version = workflow-build-v1`',
                              '`schema_version = workflow-build-v1` within `workflow_build`')
            old = old.replace('`automation.feature_kind`', '`feature_kind` within `automation`')
            old = old.replace('`verification.schema_version`', '`schema_version` within `verification`')
            if name == 'references/dashboard-output-contract.md':
                old = old.replace('prepares one trusted **`dashboard.html`** and',
                                  'prepares one trusted **Dashboard HTML artifact** and')
                old = old.replace('Place this declaration under `ui.outputs`,',
                                  'Place this declaration in `outputs` within `ui`,')
            if name == 'references/verification-catalogue.md':
                # Only the reviewed document pointers change presentation.
                old = old.replace(
                    'writing any code. The syntax lives in `references/platform-ui-contract.md`;',
                    'writing any code. The syntax lives in [Platform UI Contract](platform-ui-contract.md);')
                old = old.replace(
                    '`record-identity-v1` input policy described in `platform-ui-contract.md`. It',
                    '`record-identity-v1` input policy described in **Platform UI Contract**, cited above. It')
            new = read_reference(SKILL, name)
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
            for table in TABLE.findall(read_reference(SKILL, name)):
                for line in table.splitlines():
                    path = re.fullmatch(r'\| `([^`]+)` \| `(.*)` \|', line).group(1)
                    self.assertNotIn('.', path, name)
        dashboard = read_reference(SKILL, 'references/dashboard-output-contract.md')
        self.assertIn('in `outputs` within `ui`', dashboard)
        self.assertIn('one trusted **Dashboard HTML artifact**', dashboard)

    def test_reviewed_presentation_is_reproducible_and_idempotent(self):
        for name, old in BASELINE.items():
            expected = read_reference(SKILL, name)
            self.assertEqual(present_contracts(name, old), expected, name)
            self.assertEqual(present_contracts(name, expected), expected, name)

    def test_named_reference_routing_keeps_every_document(self):
        skill = (SKILL / 'SKILL.md').read_text()
        self.assertIn(REFERENCE_GUIDE, skill)
        self.assertEqual(len(REFERENCE_TITLES), 10)
        for path, title in REFERENCE_TITLES.items():
            self.assertIn(f'**{title}**', skill, path)
            self.assertEqual(read_reference(SKILL, path).splitlines()[0], '# ' + title, path)
            if path in CONSOLIDATED:
                physical, _ = CONSOLIDATED[path]
                if path == 'references/dashboard-output-contract.md':
                    self.assertIn('**' + title + '** section of **Platform UI Contract**, already cited above.', skill)
                else:
                    self.assertIn('section of [Platform UI contract](' + physical + ')', skill)
                self.assertFalse((SKILL / path).exists())

    def test_current_installed_guidance_reformatting_preserves_approved_bytes(self):
        documents = sorted(SKILL.rglob('*.md'))
        self.assertEqual(len(documents), 19)
        for path in documents:
            name = path.relative_to(SKILL).as_posix()
            current = path.read_text()
            self.assertEqual(present_contracts(name, current), current, name)

    def test_complete_installed_file_inventory_matches_the_serving_version(self):
        baseline = json.loads((ROOT / 'tests/fixtures/published-address-tokens-0.7.11.json').read_text())
        package = ROOT / 'plugins/motivs'
        actual = sorted(path.relative_to(package).as_posix() for path in package.rglob('*') if path.is_file())
        self.assertEqual(actual, baseline['files'])

    def test_address_shaped_tokens_are_unchanged_in_each_existing_file(self):
        baseline = json.loads((ROOT / 'tests/fixtures/published-address-tokens-0.7.11.json').read_text())
        package = ROOT / 'plugins/motivs'
        self.assertEqual(address_additions(package, baseline['files'], baseline), {})

    def test_consolidation_keeps_each_contract_body_in_full(self):
        logical = {name: read_reference(SKILL, name) for name in BASELINE}
        logical['references/platform-ui-contract.md'] = read_reference(SKILL, 'references/platform-ui-contract.md')
        assembled = assemble(logical)
        self.assertEqual(assembled['references/platform-ui-contract.md'],
                         (SKILL / 'references/platform-ui-contract.md').read_text())

    def test_new_release_names_no_new_address_shaped_tokens_or_reference_targets(self):
        baseline = json.loads((ROOT / 'tests/fixtures/published-address-tokens-0.7.11.json').read_text())
        tokens, targets = set(), set()
        for path in (ROOT / 'plugins/motivs').rglob('*'):
            if path.is_file() and path.suffix in {'.md', '.json'}:
                text = path.read_text()
                tokens.update(address_tokens(path.relative_to(ROOT / 'plugins/motivs').as_posix(), text))
                targets.update(re.findall(r'!?\[[^\]\n]+\]\(([^)]+)\)', text))
        new = tokens - set(baseline['tokens'])
        self.assertEqual(new, set())
        self.assertEqual(targets - set(baseline['markdown_targets']), set())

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
