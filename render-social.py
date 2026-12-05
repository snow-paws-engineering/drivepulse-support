"""Render the marked social link blocks from social-accounts.json."""
import argparse
from html import escape
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parent
accounts = json.loads((root / 'social-accounts.json').read_text(encoding='utf-8'))
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
args = parser.parse_args()


def render(prefix, compact=False):
    rows = []
    for account in accounts:
        name, handle, url = (escape(account[key], quote=True) for key in ('name', 'handle', 'url'))
        if compact:
            rows.append(f'    <li><a href="{url}">{name}</a></li>')
            continue
        icon = account.get('icon')
        image = (f'<img class="social-icon" src="{prefix}assets/{escape(icon)}.svg" '
                 f'alt="" aria-hidden="true" width="24" height="24">' if icon else '')
        rows.append(f'    <li><a class="social-card" href="{url}">{image}'
                    f'<span><strong>{name}</strong><small>{handle}</small></span></a></li>')
    if compact:
        rows.append(f'    <li><a href="{prefix}links/">公式リンク集</a></li>')
    css_class = '' if compact else ' class="social-cards"'
    return f'  <ul{css_class}>\n' + '\n'.join(rows) + '\n  </ul>'


for filename, prefix in (
    ('index.html', './'),
    ('manual/index.html', '../'),
    ('links/index.html', '../'),
):
    path = root / filename
    original = path.read_text(encoding='utf-8')
    updated = original
    for key in ('cards', 'footer'):
        begin = f'<!-- social:{key}:start -->'
        end = f'<!-- social:{key}:end -->'
        updated = re.sub(
            re.escape(begin) + '.*?' + re.escape(end),
            lambda _: f'{begin}\n{render(prefix, key == "footer")}\n{end}',
            updated, flags=re.DOTALL,
        )
    if args.check:
        if updated != original:
            raise SystemExit(f'Out of date: {filename}')
    else:
        path.write_text(updated, encoding='utf-8', newline='\n')
if args.check:
    print('PASS: social links match social-accounts.json')

