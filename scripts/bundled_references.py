"""Keep additive contracts in existing documents without losing their text.

Maintainer tooling only. The installed skill points to ordinary visible sections
of its existing Platform UI reference. Nothing is fetched or executed by this.
"""

CONSOLIDATED = {
    'references/dashboard-output-contract.md': (
        'references/platform-ui-contract.md',
        'Dashboard output: one shared production build workflow',
    ),
    'references/adapter-result-contract.md': (
        'references/platform-ui-contract.md', 'Adapter and result contract',
    ),
}


def markers(title):
    return (f'<!-- Begin bundled reference: {title} -->\n',
            f'<!-- End bundled reference: {title} -->\n')


def assemble(texts):
    result = dict(texts)
    for logical, (physical, title) in CONSOLIDATED.items():
        body = result.pop(logical)
        if not body.endswith('\n'):
            raise ValueError('Reference needs its original final newline')
        begin, end = markers(title)
        if begin in result[physical] or end in result[physical]:
            raise ValueError('Duplicate bundled contract section')
        result[physical] += '\n' + begin + body + end
    return result


def read_reference(directory, logical):
    if logical in CONSOLIDATED:
        physical, title = CONSOLIDATED[logical]
        body = (directory / physical).read_text()
        begin, end = markers(title)
        if body.count(begin) != 1 or body.count(end) != 1:
            raise ValueError('Missing or duplicated bundled contract section: ' + title)
        before, _, remaining = body.partition(begin)
        section, _, after = remaining.partition(end)
        if end in before or begin in after or not section.startswith('# ' + title + '\n'):
            raise ValueError('Invalid bundled contract section: ' + title)
        return section
    body = (directory / logical).read_text()
    if logical in {physical for physical, _ in CONSOLIDATED.values()}:
        body = body.split('\n<!-- Begin bundled reference:', 1)[0]
    return body
