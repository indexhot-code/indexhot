# -*- coding: utf-8 -*-
"""Update hub indexes after adding pages. Idempotent: checks for existing links first.

Usage: python3 scripts/update_hubs.py
"""
import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rd(p):
    return open(os.path.join(ROOT, p)).read()


def wr(p, s):
    open(os.path.join(ROOT, p), 'w').write(s)


def count(pattern, s):
    return len(re.findall(pattern, s))


# ---------- glossary ----------
CATS = ['core-concepts', 'retrieval-and-models', 'measurement', 'entity-and-content', 'technical-foundations']
h = rd('glossary/index.html')
cards = re.findall(r'<a href="/glossary/([^"/]+)/" class="block p-4 rounded-lg[^"]*">\s*'
                   r'<span class="block text-sm font-semibold text-gray-900">([^<]+)</span>', h)
total = len(cards)
h = re.sub(r'\d+ terms used in AI search visibility work', '%d terms used in AI search visibility work' % total, h)
defs = [{"@type": "DefinedTerm", "name": n, "url": "https://indexhot.com/glossary/%s/" % s} for s, n in cards]
h = re.sub(r'"hasDefinedTerm": \[.*?\]\n', '"hasDefinedTerm": ' + json.dumps(defs, ensure_ascii=False, indent=2) + '\n',
           h, count=1, flags=re.S)
wr('glossary/index.html', h)

counts = {}
for c in CATS:
    rel = 'glossary/category/%s/index.html' % c
    s = rd(rel)
    members = re.findall(r'<a href="/glossary/([^"/]+)/" class="block p-4 rounded-xl[^"]*">\s*'
                         r'<span class="block text-sm font-semibold text-gray-900">([^<]+)</span>', s)
    counts[c] = len(members)
    s = re.sub(r'Glossary category &middot; \d+ terms', 'Glossary category &middot; %d terms' % len(members), s)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    data = json.loads(m.group(1))
    for node in data['@graph']:
        if node.get('@type') == 'CollectionPage':
            node['mainEntity']['numberOfItems'] = len(members)
            node['mainEntity']['itemListElement'] = [
                {"@type": "ListItem", "position": i, "name": n, "url": "https://indexhot.com/glossary/%s/" % sl}
                for i, (sl, n) in enumerate(members, 1)]
    s = s[:m.start(1)] + '\n' + json.dumps(data, ensure_ascii=False, indent=2) + '\n  ' + s[m.end(1):]
    wr(rel, s)

h = rd('glossary/index.html')
for c in CATS:
    h = re.sub(r'(/glossary/category/%s/" class="hover:text-blue-600">[^<]+</a> <span class="text-sm '
               r'font-normal text-gray-400">)\(\d+\)' % c, lambda m: m.group(1) + '(%d)' % counts[c], h)
wr('glossary/index.html', h)
print('glossary', total, counts)

# ---------- section counts ----------
def card_count(pattern):
    return len(re.findall(pattern, rd('blog/index.html')))


g = rd('guides/index.html')
guides = len(re.findall(r'<a href="/guides/[^"/]+/" class="block p-6', g))
g = re.sub(r'\d+ long-form guides', '%d long-form guides' % guides, g)
wr('guides/index.html', g)

b = rd('blog/index.html')
posts = len(re.findall(r'<article class="p-6', b))
b = re.sub(r'\d+ posts', '%d posts' % posts, b)
wr('blog/index.html', b)

v = rd('vs/index.html')
vcount = len(re.findall(r'<a href="/vs/[^"/]+/" class="block p-6', v))
wr('vs/index.html', v)

t = rd('tools/index.html')
tcount = len(re.findall(r'<a href="/tools/[^"/]+/" class="block p-6', t))
wr('tools/index.html', t)

tpl = rd('templates/index.html')
tplcount = len(re.findall(r'<a href="/templates/[^"/]+/" class="block p-6', tpl))
wr('templates/index.html', tpl)

ex = rd('examples/index.html')
excount = len(re.findall(r'<a href="/examples/[^"/]+/" class="block p-6', ex))
wr('examples/index.html', ex)

a = rd('answers/index.html')
aq = len(re.findall(r'<section class="mb-10">', a))
print('counts', dict(guides=guides, posts=posts, vs=vcount, tools=tcount, templates=tplcount,
                     examples=excount, answers_page_sections=aq))
