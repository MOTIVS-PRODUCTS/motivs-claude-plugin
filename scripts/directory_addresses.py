"""Conservative source comparison, not Anthropic's private update classifier.

Do not exempt arbitrary semantic-version-shaped text: those strings can also be
abbreviated numeric hosts. Only the manifest's actual version property is release
metadata. All other dotted tokens are compared with the serving source per file.
"""

import json
from pathlib import Path
import re

BASELINE = Path(__file__).resolve().parents[1] / 'tests/fixtures/published-address-tokens-0.7.11.json'
TOKEN = re.compile(r'(?<![\w.-])[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+')


def address_tokens(name, text):
    if name == '.claude-plugin/plugin.json':
        document = json.loads(text)
        # Exempt the property, not every occurrence of its value in this file.
        document.pop('version', None)
        text = json.dumps(document)
    return set(TOKEN.findall(text))


def address_additions(package, names, baseline=None):
    if baseline is None:
        baseline = json.loads(BASELINE.read_text())
    added = {}
    for name in names:
        path = package / name
        if not path.is_file() or path.suffix.lower() not in {'.md', '.json', '.txt', '.yaml', '.yml'} and name != 'LICENSE':
            continue
        actual = address_tokens(name, path.read_text())
        extra = actual - set(baseline['per_file_tokens'].get(name, []))
        if extra:
            added[name] = sorted(extra)
    return added
