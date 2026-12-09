# -*- coding: utf-8 -*-
"""Refresh the homepage "Recently updated" block from data/recent-updates.json.

Usage: python3 scripts/refresh_home.py [YYYY-MM-DD]

The JSON is a list of entries: {"date": "2026-12-09", "kind": "Guide", "title": "...", "path": "/guides/x/", "note": "..."}
The newest six are rendered. Also sets WebPage.dateModified and the visible date.
"""
import os, sys, json, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'recent-updates.json')
PAGE = os.path.join(ROOT, 'index.html')
START = '<!-- recent-updates:start -->'
END = '<!-- recent-updates:end -->'

entries = json.load(open(DATA))
entries.sort(key=lambda e: (e['date'], e.get('order', 0)), reverse=True)
latest = entries[0]['date']
date_cls = sys.argv[1] if len(sys.argv) > 1 else latest

nice = {'Guide': 'Guide', 'Blog': 'Blog post', 'Glossary': 'Glossary', 'Answers': 'Answers',
        'Comparison': 'Comparison', 'Template': 'Template', 'Example': 'Worked example',
        'Industry': 'Industry guide', 'Tool': 'Tool'}

rows = []
for e in entries[:6]:
    rows.append('''          <li class="flex gap-3 py-3 border-b border-gray-100 last:border-0">
            <span class="text-xs font-medium text-gray-400 w-20 shrink-0 pt-1">%s</span>
            <span class="min-w-0">
              <a href="%s" class="text-sm font-semibold text-gray-900 hover:text-blue-600 transition-colors">%s</a>
              <span class="block mt-1 text-xs text-gray-500 leading-relaxed">%s &middot; %s</span>
            </span>
          </li>''' % (e['date'][5:], e['path'], e['title'], nice.get(e['kind'], e['kind']), e.get('note', '')))

block = '''<!-- recent-updates:start -->
    <section class="px-5 sm:px-6 pb-16">
      <div class="max-w-3xl mx-auto">
        <div class="flex items-baseline justify-between gap-4 mb-4">
          <h2 class="text-2xl font-bold tracking-tight text-gray-900">Recently updated</h2>
          <p class="text-xs text-gray-400">Last updated <time datetime="%s">%s</time></p>
        </div>
        <ul class="rounded-xl border border-gray-200 px-5 py-2">
%s
        </ul>
        <p class="mt-3 text-sm text-gray-500">The site is revised in batches; the date above changes whenever new guides, answers or definitions are published.</p>
      </div>
    </section>
    <!-- recent-updates:end -->''' % (date_cls, date_cls, '\n'.join(rows))

s = open(PAGE).read()
if START in s and END in s:
    s = re.sub(re.escape(START) + r'.*?' + re.escape(END), block, s, flags=re.S)
else:
    marker = '    <!-- Explore more -->'
    assert marker in s, 'anchor not found'
    s = s.replace(marker, block + '\n\n' + marker, 1)

# WebPage node with dateModified, inserted before </head>
webpage = '''  <script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "name": "IndexHot — Is your brand indexed and hot in AI search?",
  "url": "https://indexhot.com/",
  "dateModified": "%s",
  "isPartOf": {"@type": "WebSite", "name": "IndexHot", "url": "https://indexhot.com"},
  "publisher": {"@type": "Organization", "name": "IndexHot", "url": "https://indexhot.com"}
}
  </script>
</head>''' % date_cls

if '"@type": "WebPage"' in s:
    s = re.sub(r'  <script type="application/ld\+json">\n\{\n  "@context": "https://schema.org",\n  "@type": "WebPage".*?</head>',
               webpage, s, count=1, flags=re.S)
else:
    s = s.replace('</head>', webpage, 1)

open(PAGE, 'w').write(s)
print('homepage refreshed, latest', date_cls, 'entries', len(entries))
