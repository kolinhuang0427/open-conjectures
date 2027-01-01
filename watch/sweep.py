"""Compare cached public literature with all local slugs. No status changes."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import sys
from time import sleep
import unicodedata
import xml.etree.ElementTree as ET

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from tools.fetch import CACHE, fetch

CATEGORIES = 'cs.CC cs.LO cs.DS cs.DM cs.CR math.CO math.AC math.AG math.LO quant-ph'.split()
ID = re.compile(r'(?i)(?:(hexagon(?:math\.org/|:))?(\b\d{4}\.\d{4,5}|\b(?:math|quant-ph)/\d{7})(?:v\d+)?\b|\b(TR\d\d-\d{3})\b)')


def identifiers(text):
    # Hexagon and arXiv can assign the same number to unrelated papers.
    # A Markdown link's numeric caption is not a second, arXiv citation.
    text = re.sub(r'\[(\d{4}\.\d{4,5})(?:v\d+)?\]\((https?://hexagonmath\.org/\1(?:v\d+)?/?)\)',
                  r'\2', text, flags=re.I)
    for h, ax, tr in ID.findall(text):
        # A DOI suffix such as jcss.1997.1550 is not a YYMM.number record.
        if not tr and not h and '.' in ax and not 1 <= int(ax[2:4]) <= 12:
            continue
        yield tr.upper() if tr else ('hexagon:' if h else 'arxiv:') + ax


def plain(text):
    text = re.sub(r'<(script|style)\b.*?</\1>', ' ', text, flags=re.S | re.I)
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', text)).split())


def normalize(text):
    text = unicodedata.normalize('NFKD', text.casefold()).replace('γ', 'gamma')
    return ' '.join(re.findall('[a-z0-9]+', ''.join(c for c in text if not unicodedata.combining(c))))


def tsv(name):
    for line in (HERE / name).read_text().splitlines():
        if line and not line.startswith('#'):
            yield line.split('\t')


def inventory():
    numbers = dict(re.findall(r'\| (\d+) \| \[.([\w-]+).\]', (ROOT / 'README.md').read_text()))
    aliases = {numbers.get(n, n): (a.split('|'), b.split()) for n, a, b in tsv('aliases.tsv')}
    for area in ['conjectures', 'drafts']:
        for folder in sorted((ROOT / area).glob('*/')):
            if not folder.is_dir():
                continue
            keys, files = set(), []
            for file in sorted(folder.rglob('*')):
                if file.is_symlink() or not file.is_file() or '__pycache__' in file.parts:
                    continue
                try:
                    body = file.read_text()
                except UnicodeDecodeError:
                    print('binary skipped', file.relative_to(ROOT), file=sys.stderr)
                    continue
                files.append(str(file.relative_to(ROOT)))
                keys.update(('id', key) for key in identifiers(body))
                if file.name in {'CONJECTURE.md', 'PITCH.md', 'DRAFT.md'} and body.startswith('---\n'):
                    header = yaml.safe_load(body.split('\n---', 1)[0][4:])
                    keys.add(('title', normalize(header['title'])))
                    for alias in header.get('identifiers', []):
                        if not ID.fullmatch(str(alias)):
                            keys.add(('alias', normalize(str(alias))))
            terms, authors = aliases.get(folder.name, ([], []))
            keys.update(('alias', normalize(a)) for a in terms)
            keys.update(('author', normalize(a)) for a in authors)
            keys.add(('slug', normalize(folder.name)))
            yield str(folder.relative_to(ROOT)), files, sorted((kind, k) for kind, k in keys if k)


def sources(entries, year):
    # Keep the 2026 baseline available for old citations across year changes.
    for y in range(2026, max(2026, year) + 1):
        yield f'eccc-{y}.html', f'https://eccc.weizmann.ac.il/year/{y}/'
    yield 'eccc-reports.xml', 'https://eccc.weizmann.ac.il/feeds/latestReports'
    for c in CATEGORIES:
        yield f'ax-{c}-all.html', f'https://arxiv.org/list/{c}/recent?skip=0&show=2000'
    ids = sorted({key[6:] for _, _, keys in entries for kind, key in keys
                  if kind == 'id' and key.startswith('arxiv:')})
    for i in range(0, len(ids), 100):
        name = 'watch-arxiv-references' + (f'-{i}' if i else '') + '.xml'
        yield name, 'https://export.arxiv.org/api/query?id_list=' + ','.join(ids[i:i+100]) + '&max_results=100'
    yield from tsv('sources.tsv')


def empty_eccc_year(name, body):
    """Accept only an explicit, year-matched empty listing, never a blank response."""
    year = re.fullmatch(r'eccc-(\d{4})\.html', name)
    return (year is not None
            and f'All reports in year {year[1]}: No reports available!' in plain(body)
            and not re.search(r'\bTR\d\d-\d{3}\b|<div id="box">', body))


def records(name, body, warnings):
    if 'Making sure you&#39;re not a bot' in body[:500]:
        raise ValueError('challenge page')
    if name.startswith('ax-'):
        count = int(re.search(r'Total of (\d+) entries', body)[1])
        rows = re.findall(r'<dt>.*?/abs/([\d.]+).*?list-title.*?</span>(.*?)</div>.*?list-authors[^>]*>(.*?)</div>', body, re.S)
        displayed = sum(map(int, re.findall(r'showing (\d+) of', body)))
        if len(rows) != displayed:
            raise ValueError(f'parsed {len(rows)} of {displayed} displayed rows')
        if len(rows) != count:
            warnings.append([name, f'{displayed} of {count} displayed'])
        for ax, title, authors in rows:
            yield ax, plain(title if name == 'ax-cs.CR-all.html' else title + ' ' + authors)
    elif re.fullmatch(r'eccc-\d{4}\.html', name):
        report = re.compile(r'TR' + name[7:9] + r'-\d{3}\b')
        # The yearly page reverses sort order when the calendar turns. Do not
        # attach the imprint to whichever report happens to come last.
        listing = body.partition('<small>ISSN 1433-8092')[0]
        for block in listing.split('<div id="box">')[1:]:
            identifier = report.search(block)
            if not identifier:
                raise ValueError('unexpected ECCC report identifier')
            yield identifier[0], plain(block)
    elif name.endswith('.xml') or name.endswith(('-feed', '-rss')):
        tree = ET.fromstring(body)
        for item in tree.findall('{*}entry') + tree.findall('.//{*}item'):
            key = item.findtext('{*}id') or item.findtext('{*}link')
            yield key, plain(' '.join(item.itertext()))
    elif name.startswith(('watch-oa-', 'watch-citing-')):
        for item in json.loads(body)['results']:
            yield item['doi'] or item['id'], item['title'] or ''
    elif 'zenodo-' in name:
        item = json.loads(body)['metadata']
        yield item['title'], plain(item['description'])
    elif name.startswith('gh-'):
        for i, line in enumerate(body.splitlines(), 1):
            if line.strip():
                yield str(i), line
    else:
        patterns = {
            'watch-STOC': r'<LI><B>.*?</LI>',
            'watch-SODA': r'<h2 class="h2" style="text-align: center;">.*?</p>',
            'watch-venue-FOCS.html': r'<span class="paper-title">.*?</td>',
            'watch-CC-journal': r'<article class="app-card-open">.*?</article>',
            'watch-toc': r'<li><a href="/articles/v\d+a\d+/">.*?</a>',
        }
        pattern = patterns.get(name)
        if name.startswith('watch-venue-') and not pattern:
            pattern = r'<h5 class="card-title">.*?</h5>.*?<p class="card-text small authors">.*?</p>'
        if pattern:
            for i, row in enumerate(re.findall(pattern, body, re.S), 1):
                yield str(i), plain(row)
        else:
            yield name, plain(body)


def match(entries, items):
    by_key = {}
    for slug, _, keys in entries:
        for key in keys:
            by_key.setdefault(tuple(key), []).append(slug)
    words = {term for kind, term in by_key if kind != 'id'}
    pattern = re.compile(r'(?=\b(' + '|'.join(sorted(words, key=len, reverse=True)) + r')\b)')
    for name, ref, body in items:
        keys = {('id', x) for x in identifiers(ref + ' ' + body)}
        normalized = normalize(body)
        for word in set(pattern.findall(normalized)):
            keys.update((kind, word) for kind in ('alias', 'title', 'slug', 'author'))
        for key in sorted(keys & by_key.keys()):
            for slug in by_key[key]:
                if name == 'ax-cs.CR-all.html' and not slug.startswith(('drafts/', 'conjectures/proof-complexity-')):
                    continue
                yield (slug, *key, name, ref, ' '.join(body.split())[:200])


def stable_key(key):
    # Sorted 100-ID requests can move an unchanged record into a new batch.
    return re.sub(r'^watch-arxiv-references-\d+\.xml/', 'watch-arxiv-references.xml/', key)


def reference_gaps(url, rows):
    requested = set(url.split('id_list=', 1)[1].split('&', 1)[0].split(','))
    returned = {re.sub(r'v\d+$', '', key.split('/abs/')[-1]) for key, _ in rows}
    return sorted(requested - returned)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--refresh', choices=['eccc', 'primary', 'all'], help='refresh selected research feeds, not GitHub')
    cli.add_argument('--save', action='store_true', help='save the observed primary list as a comparison baseline')
    args = cli.parse_args()
    entries = list(inventory())
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / 'watch-inventory.json').write_text(json.dumps(entries, indent=2))
    items, failures, warnings = [], [], []
    year = datetime.now(timezone.utc).year
    for name, url in sources(entries, year):
        primary = name.startswith(('ax-', 'eccc-', 'watch-arxiv-references'))
        refresh = (args.refresh == 'all' or args.refresh == 'primary' and primary
                   or args.refresh == 'eccc' and name.startswith('eccc-'))
        try:
            if refresh:
                fetch(url, name, refresh=True)
                if 'arxiv.org/' in url:
                    sleep(3.1)
            body = (CACHE / name).read_text()
            rows = list(records(name, body, warnings))
            if name.startswith('watch-arxiv-references'):
                missing = reference_gaps(url, rows)
                if missing:
                    warnings.append([name, 'missing IDs ' + ', '.join(missing)])
            if (not rows and not name.startswith(('watch-ax-q', 'watch-oa-', 'watch-citing-'))
                    and not (name == f'eccc-{year}.html' and empty_eccc_year(name, body))):
                raise ValueError('no rows parsed')
            items.extend((name, *r) for r in rows)
        except (OSError, ValueError, KeyError, TypeError, ET.ParseError) as exc:
            failures.append([name, str(exc)])
    expected = {CACHE / name for name, _, _ in tsv('github.tsv')}
    github = sorted(path for path in expected if path.exists())
    for missing in sorted(expected - set(github)):
        failures.append([missing.name, 'GitHub snapshot unavailable'])
    for path in github:
        items.extend((path.name, *r) for r in records(path.name, path.read_text(), warnings))
    with (CACHE / 'watch-hits.tsv').open('w') as out:
        for hit in match(entries, items):
            print(*hit, sep='\t', file=out)
    current = {stable_key(name + '/' + key): value for name, key, value in items
               if name.startswith(('ax-', 'watch-arxiv-references'))
               or re.fullmatch(r'eccc-\d{4}\.html', name)}
    base = CACHE / 'watch-baseline.json'
    last = {stable_key(k): v for k, v in json.loads(base.read_text()).items()} if base.exists() else {}
    delta = {key: value for key, value in current.items() if last.get(key) != value}
    (CACHE / 'watch-delta.json').write_text(json.dumps(delta, indent=2))
    if args.save and not failures:
        base.write_text(json.dumps(current, indent=2))
    receipt = {
        'observed_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'slugs': len(entries), 'files': sum(len(files) for _, files, _ in entries),
        'github_files': len(github), 'primary_new_or_changed': len(delta),
        'first_baseline': not bool(last), 'failures': failures, 'warnings': warnings,
        'rows': Counter(name for name, _, _ in items),
    }
    (CACHE / 'watch-receipt.json').write_text(json.dumps(receipt, indent=2))
    print({k: v for k, v in receipt.items() if k != 'rows'})
    if failures:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
