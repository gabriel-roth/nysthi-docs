#!/usr/bin/env python3
"""Build the website's data files, and the module lists in README.md and TAGS.md.

    python3 site/build.py           write every file that's out of date
    python3 site/build.py --check   write nothing; fail if anything is out of date

See site/README.md for which files to edit and which are built.
"""
import argparse, base64, hashlib, html, io, json, re, sys
from pathlib import Path

from markdown_it import MarkdownIt
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MODULES, DOCS, SITE = ROOT / 'modules', ROOT / 'docs', ROOT / 'site'
PACK = 10           # pictures in each pics-N.json
MAX_WIDTH = 1400    # wider pictures are scaled down
QUALITY = 85        # for WebP
ABOUT = {'id': 'about', 'kind': 'about', 'name': 'About this documentation', 'desc': 'How it was tested, trigger inputs'}

MARKDOWN = MarkdownIt('commonmark', {'html': True}).enable('table')

problems = []


def problem(where, what):
    problems.append(f'{where}: {what}')


def read(path):
    return path.read_text(encoding='utf-8')


def rows(items):
    """A JSON list with one item per line, so that diffs stay readable."""
    return '[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in items) + '\n]'


def anchor(heading):
    return re.sub(r'[^a-z0-9]+', '-', heading.lower()).strip('-')


def plain(fragment):
    return html.unescape(re.sub(r'<[^>]+>', '', fragment))


# Reading the sources

def load_modules():
    """The catalog's modules in order, each with its name and tags from its page."""
    out = []
    for entry in json.loads(read(SITE / 'catalog.json')):
        slug = entry['slug']
        page = MODULES / f'{slug}.md'
        if not page.exists():
            problem('site/catalog.json', f'{slug} has no page at modules/{slug}.md')
            continue
        text = read(page)
        title = re.match(r'# (.+)\n', text)
        tags = re.search(r'^\*\*Tags:\*\* (.+)$', text, re.M)
        if not title:
            problem(page.name, 'the first line must be "# " and the module name')
        if not tags:
            problem(page.name, 'there is no **Tags:** line')
        out.append({**entry, 'id': slug.lower().replace('_', '-'), 'text': text,
                    'name': title[1] if title else slug,
                    'tags': re.findall(r'\[([^\]]+)\]\(\.\./TAGS\.md', tags[1]) if tags else []})
    listed = {m['slug'] for m in out}
    for page in sorted(MODULES.glob('*.md')):
        if page.stem not in listed:
            problem(page.name, 'this page is not in site/catalog.json')
    ids = [m['id'] for m in out]
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        problem('site/catalog.json', f'more than one module has the id {i}')
    return out


# Pages

def render(text):
    """Markdown to HTML, without the hidden notes about bugs."""
    text = re.sub(r'^<!-- bugs.*?-->\n', '', text, flags=re.S | re.M)   # on lines of their own
    text = re.sub(r'[ \t]*<!-- bugs.*?-->', '', text, flags=re.S)       # inside a line
    return MARKDOWN.render(text)


def headings(page):
    def one(m):
        level, body = m[1], m[2]
        broken = re.sub(r'(?<=[a-z])(?=[A-Z])', '<wbr>', body) if level == '1' else body
        return f'<h{level} data-id="{anchor(plain(body))}">{broken}</h{level}>'
    return re.sub(r'<h([1-6])>(.*?)</h\1>', one, page)


def links(page, where, ids):
    """Point links between pages at the site's own addresses, and open other sites in a new tab."""
    def one(m):
        target = html.unescape(m[1])
        if re.match(r'https?:', target):
            return f'<a href="{m[1]}" target="_blank" rel="noopener">'
        file, _, part = target.partition('#')
        stem = file.removeprefix('modules/').removesuffix('.md')
        if file and stem not in ids:
            problem(where, f'link to a page that does not exist: {target}')
            return m[0]
        return f'<a href="#{ids[stem] if file else ""}"' + (f' data-a="{part}"' if part else '') + '>'
    return re.sub(r'<a href="([^"]*)">', one, page)


def tables(page):
    """Make wide tables fit a phone: words stack into one block per row, and figures scroll sideways."""
    def one(m):
        table, folded = m[2], bool(m[1])
        heads = re.findall(r'<th>(.*?)</th>', table, re.S)
        cells = [plain(c) for c in re.findall(r'<td>(.*?)</td>', table, re.S)]
        if len(heads) > 3:
            values = [c for i, c in enumerate(cells) if i % len(heads)]   # without the first column
            if len(heads) == 4 and not folded and all(values) and max(map(len, values)) > 12:
                body, n = re.sub(r'<td>', '<td data-l="{}">', table), iter(range(len(cells)))
                body = re.sub(r'data-l="\{\}"', lambda _: f'data-l="{html.escape(plain(heads[next(n) % 4]))}"', body)
                table = body.replace('<table>', '<table class="stack">', 1)
            else:
                table = f'<div class="scroll">{table}</div>'
        return f'<details class="fold"><summary>Show as a table</summary>{table}</details>' if folded else table
    return re.sub(r'(<!-- fold -->\s*)?(<table>.*?</table>)', one, page, flags=re.S)


def finish(page, where, ids):
    page = re.sub(r'<!-- graph: (\w+) -->', r'<div class="graph" data-graph="\1">Loading the graph…</div>', page)
    page = links(headings(tables(page)), where, ids)
    for note in re.findall(r'<!--.*?-->', page, re.S):
        problem(where, f'unknown or misplaced comment: {note[:60]}')
    return page


def module_page(m, ids):
    """The introduction, the picture and its caption, and the rest, which the site lays out in columns."""
    where = f"{m['slug']}.md"
    text = re.sub(r'^\*\*Tags:\*\* .+\n+', '', m['text'], count=1, flags=re.M)
    found = re.search(r'^!\[([^\]]*)\]\(images/([^)]+)\.png\)\n+(?:\*(?!\*)(.+)\*\n+)?', text, re.M)
    if not found:
        problem(where, 'there is no panel picture')
        return finish(render(text), where, ids)
    if found[2] != m['slug']:
        problem(where, f"the picture should be images/{m['slug']}.png")
    caption = ''
    if found[3]:
        caption = '<figcaption>' + re.sub(r'^<p>(.*)</p>$', r'\1', render(found[3]).strip()) + '</figcaption>'
    figure = f'<figure><img data-img="{m["id"]}" alt="{html.escape(found[1])}" />{caption}</figure>'
    intro, rest = render(text[:found.start()]), render(text[found.end():])
    return finish(f'<div class="intro">{intro}</div>{figure}<div class="rest">{rest}</div>', where, ids)


def about_page(ids):
    text = re.sub(r'<!-- list -->.*?<!-- /list -->\n*', '', read(ROOT / 'README.md'), flags=re.S)
    return finish(render(text), 'README.md', ids)


# Pictures

def pictures(modules):
    """The pics-N.json files. A picture is converted again only if its PNG has changed, because
    converting gives slightly different bytes with each version of the WebP library."""
    record = SITE / 'pictures.json'
    old_hash = json.loads(read(record)) if record.exists() else {}
    old = {}
    for p in DOCS.glob('pics-*.json'):
        old.update(json.loads(read(p)))
    packs, hashes = [], {}
    for n, m in enumerate(modules):
        if n % PACK == 0:
            packs.append({})
        path = MODULES / 'images' / f"{m['slug']}.png"
        if not path.exists():
            problem(f"{m['slug']}.md", f'there is no picture at modules/images/{path.name}')
            m['w'] = m['h'] = 0
            continue
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        image = Image.open(io.BytesIO(raw))
        w, h = image.size
        if w > MAX_WIDTH:
            w, h = MAX_WIDTH, round(h * MAX_WIDTH / w)
        m['w'], m['h'] = w, h
        hashes[m['slug']] = digest
        if old_hash.get(m['slug']) == digest and m['id'] in old:
            packs[-1][m['id']] = old[m['id']]
            continue
        if (w, h) != image.size:
            image = image.resize((w, h), Image.LANCZOS)
        out = io.BytesIO()
        image.convert('RGB').save(out, 'WEBP', quality=QUALITY, method=6)
        packs[-1][m['id']] = 'data:image/webp;base64,' + base64.b64encode(out.getvalue()).decode()
    files = {DOCS / f'pics-{n}.json': '{\n' + ',\n'.join(f'{json.dumps(k)}: {json.dumps(v)}' for k, v in p.items()) + '\n}'
             for n, p in enumerate(packs)}
    files[record] = json.dumps(hashes, indent=0) + '\n'
    return files


# The lists in README.md and TAGS.md

def listed(modules):
    return ', '.join(f"[{m['name']}](modules/{m['slug']}.md)" for m in modules)


def readme(modules):
    out = [f"All {len(modules)} of its modules have a page here. They're also listed [by tag](TAGS.md), using the VCV Library's tags.\n"]
    for section in dict.fromkeys(m['section'] for m in modules):
        inside = [m for m in modules if m['section'] == section]
        families = dict.fromkeys(m['family'] for m in inside)
        if list(families) == ['']:
            out.append(f'- **{section}:** {listed(inside)}')
            continue
        out.append(f'- **{section}**')
        for family in families:
            out.append(f"    - {family or 'Others'}: {listed([m for m in inside if m['family'] == family])}")
    text = read(ROOT / 'README.md')
    if not re.search(r'<!-- list -->.*<!-- /list -->', text, re.S):
        problem('README.md', 'the <!-- list --> and <!-- /list --> marks are missing')
    return re.sub(r'<!-- list -->.*<!-- /list -->', lambda _: '<!-- list -->\n' + '\n'.join(out) + '\n<!-- /list -->', text, flags=re.S)


def tag_list(modules):
    intro = read(ROOT / 'TAGS.md').split('\n## ')[0].rstrip('\n')
    out = [intro]
    for tag in sorted({t for m in modules for t in m['tags']}, key=str.lower):
        out.append(f'## {tag}\n\n{listed([m for m in modules if tag in m["tags"]])}')
    return '\n\n'.join(out) + '\n'


# Checks across files

def check_site(modules, pages):
    page = read(DOCS / 'index.html')
    for m in re.finditer(r'(?:all|browse|the\'\}) (\d+) modules', page):
        if int(m[1]) != len(modules):
            problem('docs/index.html', f'it says "{m[0]}", but there are {len(modules)} modules')
    data = json.loads(read(DOCS / 'graphs.json'))
    script = page[page.index('SPECS={'):]
    for i, text in pages.items():
        for g in re.findall(r'data-graph="(\w+)"', text):
            spec = re.search(rf'(?<![\w.]){g}(?=[:,}}])', script)
            source = re.search(rf"^  {g}:\{{src:'(\w+)'", script, re.M)
            if not spec:
                problem(i, f'docs/index.html does not say how to draw the graph {g}')
            if (source[1] if source else g) not in data:
                problem(i, f'docs/graphs.json has no data for the graph {g}')
        for target, part in re.findall(r'<a href="#([^"]*)" data-a="([^"]*)"', text):
            if f'data-id="{part}"' not in pages[target or i]:
                problem(i, f'link to a heading that does not exist: {target or i}#{part}')


def main():
    args = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument('--check', action='store_true', help='write nothing; fail if anything is out of date')
    check = args.parse_args().check

    modules = load_modules()
    ids = {m['slug']: m['id'] for m in modules}
    pages = {'about': about_page(ids), **{m['id']: module_page(m, ids) for m in modules}}
    files = pictures(modules)
    files[DOCS / 'docs.json'] = rows({'id': i, 'html': p} for i, p in pages.items())
    files[DOCS / 'index.json'] = rows([ABOUT] + [
        {'id': m['id'], 'kind': 'module', 'slug': m['slug'], 'name': m['name'], 'section': m['section'], 'family': m['family'],
         'tags': m['tags'], 'alias': m['alias'], 'desc': m['desc'], 'w': m['w'], 'h': m['h'], 'pack': n // PACK}
        for n, m in enumerate(modules)])
    files[ROOT / 'README.md'] = readme(modules)
    files[ROOT / 'TAGS.md'] = tag_list(modules)
    check_site(modules, pages)

    if problems:
        print('Nothing was written. Fix these first:', *problems, sep='\n  ')
        return 1
    stale = [p for p, text in files.items() if not p.exists() or p.read_bytes() != text.encode()]
    extra = [p for p in DOCS.glob('pics-*.json') if p not in files]
    for p in stale:
        if not check:
            p.write_bytes(files[p].encode())
        print('Out of date:' if check else 'Wrote', p.relative_to(ROOT))
    for p in extra:
        print('No longer used, and safe to delete:', p.relative_to(ROOT))
    if not stale:
        print(f'Everything is up to date ({len(modules)} modules).')
    return 1 if check and stale else 0


if __name__ == '__main__':
    sys.exit(main())
