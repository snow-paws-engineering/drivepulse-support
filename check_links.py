"""Check local public HTML targets, assets, anchors and image accessibility."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parent

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids, self.refs, self.errors = set(), [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            if a['id'] in self.ids:
                self.errors.append('duplicate id: ' + a['id'])
            self.ids.add(a['id'])
        for key in ('href', 'src'):
            if a.get(key):
                self.refs.append(a[key])
        if tag == 'img' and ('alt' not in a or (not a['alt'] and a.get('aria-hidden') != 'true')):
            self.errors.append('image missing alt')

pages = {p: Page(p.read_text(encoding='utf-8')) for p in ROOT.rglob('*.html')}
errors, count = [], 0
for path, page in pages.items():
    errors.extend(f'{path.relative_to(ROOT)}: {e}' for e in page.errors)
    for ref in page.refs:
        url = urlsplit(ref)
        if url.scheme or url.netloc:
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        if target.is_dir():
            target /= 'index.html'
        count += 1
        if not target.is_relative_to(ROOT) or not target.is_file():
            errors.append(f'{path.name}: missing target {ref}')
        elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            errors.append(f'{path.name}: missing anchor {ref}')
assert not errors, '\n'.join(errors)
assert len([x for x in pages[ROOT/'manual/index.html'].ids if x in {
    'getting-started','vehicles','fuel','maintenance','inventory','parts','connections',
    'history-analytics','sharing','backup','preferences','plans','faq'}]) == 13
print(f'PASS: {len(pages)} HTML pages, {count} local links/assets, all 13 chapter anchors, image alt text')

