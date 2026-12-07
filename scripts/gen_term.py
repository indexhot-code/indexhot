# -*- coding: utf-8 -*-
"""Glossary term page builder. Import: from gen_term import term"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_lib import *

CATS = {'core-concepts': 'Core concepts', 'retrieval-and-models': 'Retrieval and models',
        'measurement': 'Measurement', 'entity-and-content': 'Entity and content',
        'technical-foundations': 'Technical foundations'}


def term(slug, name, cat, desc, lede, short, why, how, practice, mistakes, data, related):
    url = 'glossary/%s/' % slug
    jl = {"@context": "https://schema.org", "@graph": [
        {"@type": "DefinedTerm", "name": name, "url": SITE + '/' + url, "description": lede,
         "inDefinedTermSet": {"@type": "DefinedTermSet", "name": "IndexHot AI Search Glossary",
                              "url": SITE + "/glossary/"}},
        crumb_schema([("Home", "/"), ("Glossary", "/glossary/"), (name, None)]),
        {"@type": "Article", "headline": "What is %s?" % name, "description": desc,
         "author": {"@type": "Organization", "name": "IndexHot"},
         "dateModified": TODAY, "datePublished": TODAY,
         "publisher": {"@type": "Organization", "name": "IndexHot", "url": SITE + "/"},
         "mainEntity": {"@type": "DefinedTerm", "name": name, "url": SITE + '/' + url}}]}
    head = heads("What is %s? — IndexHot" % name, desc, url, '../../tailwind.min.css', jl)
    body = f'''  <main>
    <article class="px-5 sm:px-6 pt-10 pb-10">
      <div class="max-w-3xl mx-auto">

        <nav aria-label="Breadcrumb" class="mb-6 text-xs text-gray-500">
          <a href="/" class="hover:text-blue-600 transition-colors">Home</a>
          <span class="mx-1.5 text-gray-300">/</span>
          <a href="/glossary/" class="hover:text-blue-600 transition-colors">Glossary</a>
          <span class="mx-1.5 text-gray-300">/</span>
          <span class="text-gray-700">{name}</span>
        </nav>

        <header class="mb-8">
          <p class="text-sm font-semibold text-blue-600 mb-3">Glossary &middot; {CATS[cat]}</p>
          <h1 class="text-3xl sm:text-4xl font-bold tracking-tight text-gray-900 leading-tight">
            What is {name}?
          </h1>
        </header>

        <p class="text-xs text-gray-400 mb-6">Last updated December 2026 &middot; Reviewed against the IndexHot GEO Measurement Standard v1.0</p>

        <div class="text-lg text-gray-700 leading-relaxed border-l-4 border-blue-600 pl-4 mb-8">
          <p>{lede}</p>
        </div>

        <p class="text-gray-600 leading-relaxed mb-10">
          In short: {short}
        </p>

        <section class="mb-10">
          <h2 class="text-2xl font-bold tracking-tight text-gray-900 mb-3">Why it matters</h2>
          {why}
        </section>
        <section class="mb-10">
          <h2 class="text-2xl font-bold tracking-tight text-gray-900 mb-3">How to work with it</h2>
          {how}
        </section>
        <section class="mb-10">
          <h2 class="text-2xl font-bold tracking-tight text-gray-900 mb-3">In practice</h2>
          {practice}
        </section>
        <section class="mb-10">
          <h2 class="text-2xl font-bold tracking-tight text-gray-900 mb-3">Common mistakes</h2>
          <ul class="list-disc pl-5 space-y-2 text-gray-600 leading-relaxed marker:text-blue-500">
{''.join('<li>%s</li>' % m for m in mistakes)}
          </ul>
        </section>
        <section class="mb-10">
          <h2 class="text-2xl font-bold tracking-tight text-gray-900 mb-3">Where it shows up in the data</h2>
          {data}
        </section>

        <section class="mt-12 pt-8 border-t border-gray-100">
          <h2 class="text-lg font-semibold text-gray-900 mb-4">Related terms</h2>
          <div class="flex flex-wrap gap-x-4 gap-y-2 text-sm">
{''.join('            <a href="/glossary/%s/" class="text-blue-600 hover:text-blue-700">%s</a>' % (s, n) for s, n in related)}
          </div>
          <p class="mt-4 text-sm text-gray-500">Browse the <a href="/glossary/category/{cat}/" class="text-blue-600 hover:text-blue-700">{CATS[cat]}</a> category, or the full <a href="/glossary/" class="text-blue-600 hover:text-blue-700">glossary</a>.</p>
        </section>

        <section class="mt-10 rounded-xl border border-blue-200 bg-blue-50 p-6">
          <h2 class="text-lg font-semibold text-gray-900">Check your own brand for free</h2>
          <p class="mt-2 text-sm text-gray-600 leading-relaxed">Fifty prompts, the same coding rules, a report you can compare against next quarter.</p>
          <a href="/" class="mt-4 inline-block px-5 py-3 rounded-lg bg-blue-600 text-white font-semibold text-sm hover:bg-blue-700 transition-colors">Run the free check</a>
        </section>
      </div>
    </article>
  </main>

'''
    out = head + nav() + body + TAIL
    write(url + 'index.html', out)
    return len(desc), words(out)
