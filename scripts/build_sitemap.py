# -*- coding: utf-8 -*-
"""Rebuild sitemap.xml from every index.html on disk. Usage: python3 scripts/build_sitemap.py [date]"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = sys.argv[1] if len(sys.argv) > 1 else '2026-12-04'
pages = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in ('.git', 'scripts')]
    if 'index.html' in fn:
        rel = os.path.relpath(os.path.join(dp, 'index.html'), ROOT).replace('\\', '/').replace('index.html', '')
        pages.append('/' + rel)


def prio(p):
    if p == '/':
        return '1.0', 'daily'
    d = p.strip('/').count('/')
    if d == 1:
        return '0.9', 'weekly'
    if d == 2:
        return '0.8', 'monthly'
    return '0.7', 'monthly'


out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in sorted(pages):
    pr, ch = prio(p)
    out.append('  <url>\n    <loc>https://indexhot.com%s</loc>\n    <lastmod>%s</lastmod>\n'
               '    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>' % (p, DATE, ch, pr))
out.append('</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('\n'.join(out) + '\n')
print('pages', len(pages))
