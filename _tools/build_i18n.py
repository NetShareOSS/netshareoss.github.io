#!/usr/bin/env python3
"""Generate the localized pages of netfshare.site (Python 3 stdlib only).

    python3 _tools/build_i18n.py

Edit the sources below, then rerun; never edit the generated pages by hand.
  _src/<page>/index.html      page templates: {{key}} = string, {{@name}} = value computed here
  _i18n/<lang>.json           strings (HTML); en.json is the reference for every key. Each faq.items.<name>
                              {question, answer} becomes one FAQ entry, in en.json order
  changelog/changelog.md      English changelog (also served as is)
  _i18n/changelog/<lang>.md   translated changelogs (keep "## x.y.z - date" and "- New:/Improved:/Fixed:")
  <page>/index.md             English Markdown pages for AI/LLM readers. No front matter: with it, GitHub Pages
                              renders the file to HTML and the .md URL returns 404
Output: /index.html, /<page>/index.html, /<lang>/<page>/index.html, /<lang>/changelog/changelog.md,
sitemap.xml, llms-full.txt. Missing or broken translations fall back to English and are printed as warnings.
Rerun after editing CSS/JS too: asset URLs carry a content hash for cache busting.
"""

import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = 'https://netfshare.site'
DEFAULT_LANG = 'en'
LANGUAGES = {  # URL slug: (BCP 47 tag, native name)
    'en': ('en', 'English'),
    'tr': ('tr', 'Türkçe'),
    'ar': ('ar', 'العربية'),
    'id': ('id', 'Bahasa Indonesia'),
    'ko': ('ko', '한국어'),
    'ru': ('ru', 'Русский'),
    'de': ('de', 'Deutsch'),
    'pt-br': ('pt-BR', 'Português (Brasil)'),
    'vi': ('vi', 'Tiếng Việt'),
}
RTL_LANGUAGES = {'ar'}
PAGES = {  # page path: (sitemap changefreq, priority); order is the sitemap order
    '': ('weekly', '1.0'),
    'technology/': ('monthly', '0.7'),
    'changelog/': ('weekly', '0.8'),
    'download-macos/': ('monthly', '0.8'),
    'faq/': ('monthly', '0.7'),
    'support/': ('monthly', '0.7'),
    'privacy/': ('monthly', '0.5'),
    'terms/': ('monthly', '0.5'),
}
LLMS_FULL_INTRO = (
    '# Netshare - Full Documentation\n\n'
    '> This is the expanded llms.txt for Netshare, containing full content from all site pages '
    'for AI/LLM consumption with larger context windows.'
)
UNTRANSLATED_SITEMAP_URLS = [('llms.txt', 'monthly', '0.3'), ('llms-full.txt', 'monthly', '0.3')]

PLACEHOLDER = re.compile(r'\{\{\s*(@?[\w.-]+)(?:\s+([^\s}]+))?\s*\}\}')
TRANSLATED_ONLY = re.compile(r'[ \t]*<!-- translated-only -->\n(.*?)[ \t]*<!-- /translated-only -->\n', re.S)
MARKUP = re.compile(r'<[^>]+>|\{\{[^}]+\}\}')
FAQ_QUESTION = re.compile(r'(faq\.items\.[\w-]+\.)question')
MARKDOWN_FOOTER = re.compile(r'\n---\n\n\*This is a markdown version of [^\n]*\*\s*\Z')
CHANGELOG_LABEL = re.compile(r'- (New|Improved|Fixed): \S')
GLOBE_ICON = (
    '<svg class="lang-switcher-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10" />'
    '<path d="M2 12h20" /><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 '
    '15.3 15.3 0 0 1 4-10z" /></svg>'
)

warnings = []


def warn(lang, message):
    warnings.append(f'[{lang}] {message}')


def flatten(tree, prefix=''):
    flat = {}
    for key, value in tree.items():
        if isinstance(value, dict):
            flat.update(flatten(value, f'{prefix}{key}.'))
        else:
            flat[f'{prefix}{key}'] = value
    return flat


def load_strings(lang, reference):
    path = ROOT / '_i18n' / f'{lang}.json'
    if not path.exists():
        warn(lang, f'{path.relative_to(ROOT)} not found, the whole site falls back to English')
        return dict(reference or {})
    strings = flatten(json.loads(path.read_text(encoding='utf-8')))
    if reference is None:
        return strings
    for key in strings.keys() - reference.keys():
        warn(lang, f'unused key {key}')
    merged = {}
    for key, english in reference.items():
        value = strings.get(key)
        if not isinstance(value, str) or not value.strip():
            warn(lang, f'missing key {key}, using English')
        elif sorted(MARKUP.findall(value)) != sorted(MARKUP.findall(english)):
            warn(lang, f'markup in {key} differs from English, using English')
        else:
            merged[key] = value
            continue
        merged[key] = english
    return merged


def page_url(lang, page):
    return '/' + ('' if lang == DEFAULT_LANG else f'{lang}/') + page


def markdown_path(page):
    return page + ('changelog.md' if page == 'changelog/' else 'index.md')


def asset_url(path):
    digest = hashlib.sha256((ROOT / path.lstrip('/')).read_bytes()).hexdigest()[:8]
    return f'{path}?v={digest}'


def head_links(lang, page):
    links = [f'<link rel="canonical" href="{ORIGIN}{page_url(lang, page)}">']
    links += [
        f'<link rel="alternate" hreflang="{tag}" href="{ORIGIN}{page_url(slug, page)}">'
        for slug, (tag, _) in LANGUAGES.items()
    ]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{page_url(DEFAULT_LANG, page)}">')
    if lang == DEFAULT_LANG:
        links.append(f'<link rel="alternate" type="text/markdown" href="{ORIGIN}/{markdown_path(page)}">')
    return '\n'.join(links)


def lang_switcher(lang, page, label):
    current = ' aria-current="true"'
    items = [
        f'        <li><a href="{page_url(slug, page)}" hreflang="{tag}" lang="{tag}"'
        f'{current if slug == lang else ""}>{name}</a></li>'
        for slug, (tag, name) in LANGUAGES.items()
    ]
    tag, name = LANGUAGES[lang]
    return '\n'.join([
        '<details class="lang-switcher">',
        f'    <summary aria-label="{escape_attribute(label)}: {name}">',
        f'        {GLOBE_ICON}',
        f'        <span class="lang-switcher-name" lang="{tag}">{name}</span>',
        f'        <span class="lang-switcher-code" aria-hidden="true">{lang.split("-")[0].upper()}</span>',
        '    </summary>',
        '    <ul class="lang-switcher-menu">',
        *items,
        '    </ul>',
        '</details>',
    ])


def faq_items(strings):
    matches = filter(None, map(FAQ_QUESTION.fullmatch, strings))
    return [(strings[match.group()], strings[f'{match.group(1)}answer']) for match in matches]


def faq_list(items):
    return '\n'.join(f'<h2>{question}</h2>\n<p>{answer}</p>' for question, answer in items)


def faq_schema(items):
    entries = [
        {
            '@type': 'Question',
            'name': plain_text(question),
            'acceptedAnswer': {'@type': 'Answer', 'text': plain_text(answer)},
        }
        for question, answer in items
    ]
    return json.dumps(entries, ensure_ascii=False, indent=4)


def plain_text(value):
    return html.unescape(MARKUP.sub('', value))


def escape_attribute(value):
    return value.replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


def inside_tag(text, position):
    return text.rfind('<', 0, position) > text.rfind('>', 0, position)


def line_indent(text, position):
    prefix = text[text.rfind('\n', 0, position) + 1:position]
    return prefix if not prefix.strip() else ''


def render(text, resolve):
    def replace(match):
        value = resolve(match.group(1), match.group(2))
        if inside_tag(text, match.start()):
            return escape_attribute(value)
        return value.replace('\n', '\n' + line_indent(text, match.start()))

    return PLACEHOLDER.sub(replace, text)


def render_page(template, lang, page, strings):
    build_values = {
        '@lang': LANGUAGES[lang][0],
        '@dir': 'rtl' if lang in RTL_LANGUAGES else 'ltr',
        '@base': page_url(lang, ''),
        '@url': ORIGIN + page_url(lang, page),
        '@en_url': page_url(DEFAULT_LANG, page),
        '@head_links': head_links(lang, page),
        '@lang_switcher': lang_switcher(lang, page, strings['common.language']),
    }

    def resolve(name, argument):
        if name == '@asset':
            return asset_url(argument)
        if name == '@faq_list':
            return render(faq_list(faq_items(strings)), resolve)
        if name == '@faq_schema':
            return faq_schema(faq_items(strings))
        if name in build_values:
            return build_values[name]
        if name in strings:
            return render(strings[name], resolve)
        sys.exit(f'error: _src/{page}index.html uses {{{{{name}}}}}, which is not in _i18n/en.json')

    if lang == DEFAULT_LANG:
        template = TRANSLATED_ONLY.sub('', template)
    else:
        template = TRANSLATED_ONLY.sub(r'\1', template)
    banner = f'<!-- Generated by _tools/build_i18n.py from _src/{page}index.html. Do not edit. -->\n'
    return render(template, resolve).replace('<!DOCTYPE html>\n', '<!DOCTYPE html>\n' + banner, 1)


def split_releases(markdown):
    preamble, *blocks = re.split(r'^## ', markdown, flags=re.M)
    return preamble, {block.split()[0]: block for block in blocks}


def change_labels(block):
    return [
        match.group(1) if (match := CHANGELOG_LABEL.match(line)) else '?'
        for line in block.splitlines()
        if line.startswith('- ')
    ]


def build_changelog(lang):
    english_markdown = (ROOT / 'changelog' / 'changelog.md').read_text(encoding='utf-8')
    source = ROOT / '_i18n' / 'changelog' / f'{lang}.md'
    if not source.exists():
        warn(lang, f'{source.relative_to(ROOT)} not found, using the English changelog')
        return english_markdown
    _, english = split_releases(english_markdown)
    preamble, translated = split_releases(source.read_text(encoding='utf-8'))
    for version in translated.keys() - english.keys():
        warn(lang, f'changelog release {version} is not in changelog/changelog.md, dropped')
    releases = []
    for version, english_block in english.items():
        block = translated.get(version)
        if block is None:
            warn(lang, f'changelog release {version} is not translated, using English')
            block = english_block
        elif change_labels(block) != change_labels(english_block):
            warn(lang, f'changelog release {version} must keep the English "- New:/Improved:/Fixed:" bullets, using English')
            block = english_block
        else:
            block = english_block.split('\n', 1)[0] + '\n' + block.split('\n', 1)[1]
        releases.append('## ' + block.rstrip('\n') + '\n')
    return preamble.rstrip('\n') + '\n\n' + '\n'.join(releases)


def build_sitemap():
    entries = []
    for page, (changefreq, priority) in PAGES.items():
        alternates = [(tag, page_url(slug, page)) for slug, (tag, _) in LANGUAGES.items()]
        alternates.append(('x-default', page_url(DEFAULT_LANG, page)))
        for slug in LANGUAGES:
            entries.append([
                f'    <loc>{ORIGIN}{page_url(slug, page)}</loc>',
                *(f'    <xhtml:link rel="alternate" hreflang="{tag}" href="{ORIGIN}{url}"/>' for tag, url in alternates),
                f'    <changefreq>{changefreq}</changefreq>',
                f'    <priority>{priority}</priority>',
            ])
    for path, changefreq, priority in UNTRANSLATED_SITEMAP_URLS:
        entries.append([
            f'    <loc>{ORIGIN}/{path}</loc>',
            f'    <changefreq>{changefreq}</changefreq>',
            f'    <priority>{priority}</priority>',
        ])
    urls = ''.join('  <url>\n' + '\n'.join(lines) + '\n  </url>\n' for lines in entries)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        f'{urls}</urlset>\n'
    )


def build_llms_full():
    documents = [LLMS_FULL_INTRO]
    for page in PAGES:
        markdown = (ROOT / markdown_path(page)).read_text(encoding='utf-8')
        documents.append(f'Source: {ORIGIN}/{page}\n\n{MARKDOWN_FOOTER.sub("", markdown).strip()}')
    return '\n\n---\n\n'.join(documents) + '\n'


def write(path, content):
    if path.exists() and path.read_text(encoding='utf-8') == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8', newline='\n')
    return True


def main():
    english = load_strings(DEFAULT_LANG, None)
    outputs = {ROOT / 'sitemap.xml': build_sitemap(), ROOT / 'llms-full.txt': build_llms_full()}
    for lang in LANGUAGES:
        strings = english if lang == DEFAULT_LANG else load_strings(lang, english)
        out_dir = ROOT if lang == DEFAULT_LANG else ROOT / lang
        for page in PAGES:
            template = (ROOT / '_src' / page / 'index.html').read_text(encoding='utf-8')
            outputs[out_dir / page / 'index.html'] = render_page(template, lang, page, strings)
        if lang != DEFAULT_LANG:
            outputs[out_dir / 'changelog' / 'changelog.md'] = build_changelog(lang)
    changed = [path for path, content in outputs.items() if write(path, content)]
    for path in changed:
        print(f'updated {path.relative_to(ROOT)}')
    for message in warnings:
        print(f'warning: {message}', file=sys.stderr)
    print(f'{len(outputs)} files, {len(changed)} updated, {len(warnings)} warnings')


if __name__ == '__main__':
    main()
