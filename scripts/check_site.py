# -*- coding: utf-8 -*-
"""Full-site validation. Usage: python3 scripts/check_site.py"""
import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errs, warns, pages = [], [], []

for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in ('.git', 'scripts')]
    if 'index.html' in fn:
        pages.append(os.path.relpath(os.path.join(dp, 'index.html'), ROOT).replace('\\', '/'))

tot = 0


def clean(s):
    s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'&[a-z]+;', ' ', s)
    return s


for p in pages:
    full = os.path.join(ROOT, p)
    rel = os.path.dirname(p)
    s = open(full).read()
    tot += len(clean(s).split())
    if '<html lang="en"' not in s:
        errs.append((p, 'no lang'))
    if not re.search(r'<title>.+?</title>', s, re.S):
        errs.append((p, 'no title'))
    m2 = re.search(r'<meta name="description" content="(.*?)"', s, re.S)
    if not m2:
        errs.append((p, 'no description'))
    else:
        L = len(m2.group(1))
        if L < 70 or L > 160:
            warns.append((p, 'desc %d' % L))
    m3 = re.search(r'<link rel="canonical" href="(.*?)"', s)
    exp = 'https://indexhot.com/' + (rel + '/' if rel not in ('', '.') else '')
    if not m3:
        errs.append((p, 'no canonical'))
    elif m3.group(1) != exp:
        errs.append((p, 'canonical %s' % m3.group(1)))
    if 'name="twitter:card"' not in s:
        errs.append((p, 'no twitter card'))
    if len(re.findall(r'<h1[ >]', s)) != 1:
        errs.append((p, 'h1 count %d' % len(re.findall(r'<h1[ >]', s))))
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            json.loads(blk)
        except Exception as e:
            errs.append((p, 'jsonld %s' % e))
    css = re.search(r'href="([^"]*tailwind\.min\.css)"', s)
    if not css:
        errs.append((p, 'no css link'))
    elif not os.path.exists(os.path.join(ROOT, os.path.normpath(os.path.join(rel, css.group(1))))):
        errs.append((p, 'css path %s' % css.group(1)))
    for href in re.findall(r'href="(/[^"#?]*)"', s):
        if href.endswith(('.xml', '.txt')):
            continue
        t = href.strip('/')
        cand = os.path.join(ROOT, t, 'index.html') if t else os.path.join(ROOT, 'index.html')
        if not os.path.exists(cand):
            errs.append((p, 'dead %s' % href))

sm = open(os.path.join(ROOT, 'sitemap.xml')).read()
print('pages', len(pages), 'words', tot, 'sitemap', sm.count('<loc>'))
print('errors', len(errs))
for e in errs[:40]:
    print(' E', e)
print('warnings', len(warns))
for w in warns[:20]:
    print(' W', w)
