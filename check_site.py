from pathlib import Path
import json
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

from bs4 import BeautifulSoup

root = Path('outputs/wiki')
index = (root / 'index.html').read_text(encoding='utf-8')
assert '__DATA__' not in index and '__APP__' not in index
start = index.index('const data=') + len('const data=')
data, _ = json.JSONDecoder().raw_decode(index, start)
sections = {s["id"] for p in data["pages"] for s in p["sections"] if s["id"]}
assert {'0.0', '0.1', 'B.1', 'B.8', '49.6'} <= sections
assert len(data['labs']) == 17
for name, _, _, key, _ in data['labs']:
    assert key in sections and (root / (name + '.html')).is_file(), name

def check_links(html, source):
    for tag in BeautifulSoup(html, 'html.parser').select('[href], [src]'):
        link = tag.get('href') or tag.get('src') or ''
        dest = urlsplit(link)
        if dest.scheme:
            assert dest.scheme in {'https', 'http', 'data', 'mailto'}, (source, link[:100])
            continue
        assert not dest.netloc and not dest.path.startswith('/'), (source, link)
        if dest.path:
            path = (root / unquote(dest.path)).resolve()
            assert path.is_relative_to(root.resolve()) and path.is_file(), (source, link)

for page in data['pages']:
    for section in page['sections']:
        check_links(section['html'], section['id'])
for path in root.glob('*.html'):
    check_links(path.read_text(encoding='utf-8'), path.name)
for path in root.iterdir():
    if path.suffix in {'.xlsx', '.zip'}:
        with ZipFile(path) as archive:
            assert archive.testzip() is None, path
print(f"{len(sections)} sections, {len(data['labs'])} interactive labs, {len(list(root.iterdir()))} published files")
