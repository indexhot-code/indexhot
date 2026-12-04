# -*- coding: utf-8 -*-
"""Shared page builders for indexhot.com. Import from a generator script:

    import sys; sys.path.insert(0, 'scripts')
    from gen_lib import *
"""
import os, re, json, html as _h

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://indexhot.com'
TODAY = '2026-12-04'
NAV = [('Blog', '/blog/'), ('Guides', '/guides/'), ('Answers', '/answers/'),
       ('Tools', '/tools/'), ('Methodology', '/methodology/'), ('Data', '/data/'), ('About', '/about/')]

P = '<p class="text-gray-600 leading-relaxed mb-4">%s</p>'
P2 = '<p class="text-gray-600 leading-relaxed">%s</p>'
LI = '<ul class="list-disc pl-5 space-y-2 text-gray-600 leading-relaxed marker:text-blue-500 mb-4">%s</ul>'
BOX = '<div class="rounded-xl border border-blue-200 bg-blue-50 p-5 my-5"><p class="text-sm text-gray-700 leading-relaxed">%s</p></div>'
H2 = '<h2 class="text-2xl font-bold tracking-tight text-gray-900 mt-10 mb-3">%s</h2>'
H3 = '<h3 class="text-lg font-semibold text-gray-900 mt-6 mb-2">%s</h3>'


def li(*items):
    return LI % ''.join('<li>%s</li>' % i for i in items)


def esc(s):
    return _h.escape(s, quote=True)


def heads(title, desc, url, css, jsonld, ogtype='website'):
    u = SITE + '/' + url
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}" />
  <link rel="canonical" href="{u}" />
  <meta property="og:type" content="{ogtype}" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(desc)}" />
  <meta property="og:url" content="{u}" />
  <meta property="og:site_name" content="IndexHot" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(title)}" />
  <meta name="twitter:description" content="{esc(desc)}" />
  <link rel="stylesheet" href="{css}" />
  <style>
    body {{ font-family: ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
  </style>
  <script type="application/ld+json">
{json.dumps(jsonld, ensure_ascii=False, indent=2)}
  </script>
</head>
<body class="bg-white text-gray-800 antialiased">
'''


def nav(active=''):
    def d(label, href):
        cls = 'text-blue-600' if href == active else 'text-gray-600 hover:text-blue-600 transition-colors'
        return f'        <a href="{href}" class="text-sm font-medium {cls}">{label}</a>'
    def m(label, href):
        cls = 'text-blue-600' if href == active else 'text-gray-600 hover:text-blue-600 transition-colors'
        return f'      <a href="{href}" class="block py-2.5 text-sm font-medium {cls}">{label}</a>'
    return f'''  <header class="sticky top-0 z-20 bg-white/90 backdrop-blur border-b border-gray-100">
    <div class="max-w-3xl mx-auto px-5 sm:px-6 h-16 flex items-center justify-between">
      <a href="/" class="text-xl font-bold tracking-tight text-gray-900">
        Index<span class="text-blue-600">Hot</span>
      </a>
      <nav class="hidden md:flex items-center gap-6">
{chr(10).join(d(l, h) for l, h in NAV)}
      </nav>
      <button id="menu-btn" type="button" aria-label="Open menu" aria-expanded="false"
        class="md:hidden flex items-center justify-center w-10 h-10 -mr-2 rounded-lg text-gray-600 hover:text-blue-600 hover:bg-gray-100 transition-colors">
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
        </svg>
      </button>
    </div>
    <nav id="mobile-menu" class="hidden md:hidden px-5 pb-4 pt-2 border-t border-gray-100 bg-white">
{chr(10).join(m(l, h) for l, h in NAV)}
    </nav>
  </header>
'''


TAIL = '''  </main>

  <footer class="border-t border-gray-100 px-5 sm:px-6 py-8">
    <div class="max-w-3xl mx-auto text-center text-sm text-gray-400">
      &copy; 2026 IndexHot. All rights reserved.
    </div>
  </footer>

  <script>
    (function () {
      var menuBtn = document.getElementById('menu-btn');
      var mobileMenu = document.getElementById('mobile-menu');
      menuBtn.addEventListener('click', function () {
        var isHidden = mobileMenu.classList.toggle('hidden');
        menuBtn.setAttribute('aria-expanded', String(!isHidden));
      });
      mobileMenu.addEventListener('click', function (e) {
        if (e.target.tagName === 'A') {
          mobileMenu.classList.add('hidden');
          menuBtn.setAttribute('aria-expanded', 'false');
        }
      });
    })();
  </script>
</body>
</html>
'''


CTA = '''        <section class="mt-10 rounded-xl border border-blue-200 bg-blue-50 p-6">
          <h2 class="text-lg font-semibold text-gray-900">Check your own brand for free</h2>
          <p class="mt-2 text-sm text-gray-600 leading-relaxed">Fifty prompts, the same coding rules, a report you can compare against next quarter.</p>
          <a href="/" class="mt-4 inline-block px-5 py-3 rounded-lg bg-blue-600 text-white font-semibold text-sm hover:bg-blue-700 transition-colors">Run the free check</a>
        </section>'''


def crumb(items):
    parts = []
    for label, href in items:
        parts.append(f'<a href="{href}" class="hover:text-blue-600">{label}</a>' if href
                     else f'<span class="text-gray-700">{label}</span>')
    return ('        <nav class="mb-6 text-xs text-gray-500">\n          ' +
            '<span class="mx-1.5 text-gray-300">/</span>'.join(parts) + '\n        </nav>\n')


def crumb_schema(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": l, "item": (SITE + h if h else SITE + '/')}
        for i, (l, h) in enumerate(items, 1)]}


def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in faqs]}


def article_schema(headline, url, desc, section='Guide', pubdate=TODAY):
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": headline, "url": SITE + '/' + url, "description": desc,
         "datePublished": pubdate, "dateModified": pubdate,
         "author": {"@type": "Organization", "name": "IndexHot", "url": SITE + "/"},
         "publisher": {"@type": "Organization", "name": "IndexHot", "url": SITE + "/"},
         "articleSection": section, "inLanguage": "en"}]}


def related_block(items):
    out = ['        <section class="mt-12 pt-8 border-t border-gray-100">',
           '          <h2 class="text-lg font-semibold text-gray-900 mb-4">Related reading</h2>',
           '          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">']
    for href, label, desc in items:
        out += [f'            <a href="{href}" class="block p-4 rounded-xl border border-gray-200 hover:border-blue-300 hover:shadow-sm transition">',
                f'              <span class="block text-sm font-semibold text-gray-900">{label}</span>',
                f'              <span class="block mt-1 text-xs text-gray-500 leading-relaxed">{desc}</span>',
                '            </a>']
    out += ['          </div>', '        </section>']
    return '\n'.join(out)


def terms_block(items):
    links = '\n'.join(f'            <a href="/glossary/{s}/" class="text-blue-600 hover:text-blue-700">{n}</a>' for s, n in items)
    return ('        <section class="mt-12 pt-8 border-t border-gray-100">\n'
            '          <h2 class="text-lg font-semibold text-gray-900 mb-4">Glossary terms behind this</h2>\n'
            '          <div class="flex flex-wrap gap-x-4 gap-y-2 text-sm">\n' + links + '\n          </div>\n        </section>')


def faq_block(faqs, heading='Frequently asked questions', hcls='text-2xl'):
    out = ['        <section class="mt-12">',
           f'          <h2 class="{hcls} font-bold tracking-tight text-gray-900 mb-6">{heading}</h2>',
           '          <div class="space-y-5">']
    for q, a in faqs:
        out += ['            <div class="rounded-xl border border-gray-200 p-5">',
                f'              <h3 class="font-semibold text-gray-900">{q}</h3>',
                f'              <p class="text-gray-600 leading-relaxed mt-2">{a}</p>',
                '            </div>']
    out += ['          </div>', '        </section>']
    return '\n'.join(out)


def write(rel, s):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(s)


def words(s):
    s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'&[a-z]+;', ' ', s)
    return len(s.split())


def page(rel_dir, kicker, h1, desc, lede, sections, faqs, related, terms,
         crumb_items, active, pubdate=TODAY, date_h='December 4, 2026', section='Guide'):
    """sections: list of (anchor, heading, body_html) or (None, heading, body) for no anchor."""
    url = rel_dir.strip('/') + '/'
    head = heads(h1 + ' — IndexHot', desc, url, '../../tailwind.min.css',
                 article_schema(h1, url, desc, section, pubdate), ogtype='article')
    jl = json.loads(re.search(r'<script type="application/ld\+json">\n(.*?)\n  </script>', head, re.S).group(1))
    jl['@graph'].append(crumb_schema(crumb_items + [(h1.split(':')[0][:60], None)]))
    if faqs:
        jl['@graph'].append(faq_schema(faqs))
    head = re.sub(r'<script type="application/ld\+json">\n.*?\n  </script>',
                  '<script type="application/ld+json">\n' + json.dumps(jl, ensure_ascii=False, indent=2) + '\n  </script>',
                  head, flags=re.S)

    anchored = [(a, h) for a, h, _ in sections if a]
    toc = ''
    if len(anchored) >= 4:
        items = '\n'.join(f'            <li><a href="#{a}" class="hover:text-blue-600">{h}</a></li>' for a, h in anchored)
        toc = f'''
        <nav class="rounded-xl border border-gray-200 bg-gray-50 p-5 mb-10">
          <h2 class="text-sm font-semibold text-gray-900">On this page</h2>
          <ol class="mt-3 space-y-1 text-sm text-gray-600 list-decimal pl-5 marker:text-blue-500">
{items}
          </ol>
        </nav>
'''
    body = [f'''  <main>
    <article class="px-5 sm:px-6 pt-10 pb-10">
      <div class="max-w-3xl mx-auto">

{crumb(crumb_items)[:-1]}
        <header class="mb-8">
          <p class="text-sm font-semibold text-blue-600 mb-3">{kicker}</p>
          <h1 class="text-3xl sm:text-4xl font-bold tracking-tight text-gray-900 leading-tight">
            {h1}
          </h1>
          <p class="mt-4 text-sm text-gray-400">
            By <span class="font-medium text-gray-600">IndexHot Team</span> &middot; <time datetime="{pubdate}">{date_h}</time> &middot; {len(sections)} sections
          </p>
        </header>

        <div class="text-lg text-gray-700 leading-relaxed border-l-4 border-blue-600 pl-4 mb-10">
          <p>{lede}</p>
        </div>
{toc}''']
    for a, h, b in sections:
        idattr = f' id="{a}"' if a else ''
        body.append(f'''        <section{idattr} class="mb-10">
          <h2 class="text-2xl font-bold tracking-tight text-gray-900 mb-3">{h}</h2>
{b}
        </section>
''')
    if faqs:
        body.append(faq_block(faqs))
        body.append('')
    if related:
        body.append(related_block(related))
        body.append('')
    if terms:
        body.append(terms_block(terms))
        body.append('')
    body.append(CTA)
    body.append('      </div>\n    </article>')
    out = head + nav(active) + '\n'.join(body) + '\n' + TAIL
    write(os.path.join(rel_dir, 'index.html'), out)
    return words(out)
