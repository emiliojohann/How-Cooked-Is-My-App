"""Run with python3 tests/check.py. No network, no packages, no app files."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
links = re.compile(r'\]\(([^)]+)\)')
ids = set()
for name, prefix, source in [('ios', 'IOS', 'apple'), ('android', 'AND', 'google')]:
    rows = [line for line in (root / 'checks' / (name + '.md')).read_text().splitlines()
            if line.startswith('- [ ]')]
    index = (root / 'references' / (source + '.md')).read_text()
    assert len(rows) == 28, name
    for n, row in enumerate(rows, 1):
        code = f'{prefix}-{n:02}'
        assert row.startswith(f'- [ ] **{code}** '), row
        url, = links.findall(row)
        assert url.startswith('https://') and url in index, code
        ids.add(code)
    example = (root / 'examples' / (name + '-report.md')).read_text()
    sample = re.findall(r'(?:IOS|AND)-\d+', example)
    assert sample and all(i.startswith(prefix) and i in ids for i in sample)
    print(name, len(rows), 'checks with indexed references')
for path in root.rglob('*.md'):
    for href in links.findall(path.read_text()):
        if not href.startswith('https://'):
            assert (path.parent / href).is_file(), (path, href)
assert len(ids) == 56
print('All local links and example IDs valid.')
