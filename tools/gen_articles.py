"""Genera /articles/*.html y /articles/index.html a partir de articulos-borrador/*.md
con la plantilla de our-story.html (encabezado, pie, analytics).

Uso:  python tools/gen_articles.py <repo> [AAAA-MM-DD]
      La fecha es datePublished (por omisión, hoy). Regenerar el día de la publicación.
El texto va tal cual del .md (temas de salud: no se cambian frases ni cifras aquí).
Los datos de cada artículo (slug, title, description) salen del comentario de arriba del .md."""
import html, json, re, sys, datetime
from pathlib import Path

repo = Path(sys.argv[1])
DATE = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
SITE = 'https://certifyyourfuture.org'
ORDER = ['how-to-read-a-supplement-label', 'supplements-personal-trainer-scope-of-practice',
         'creatine-and-caffeine-evidence']
tpl = (repo / 'our-story.html').read_text(encoding='utf-8')
e = lambda s: html.escape(s, quote=True)


def inline(t):
    t = e(t).replace('&quot;', '"').replace('&#x27;', "'")
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2).replace("&amp;", "&").replace("&", "&amp;")}">{m.group(1)}</a>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    return t


def md_to_html(md):
    out, para, lst = [], [], None
    def flush():
        nonlocal para, lst
        if para:
            text = ' '.join(para)
            links = re.fullmatch(r'(\[[^\]]+\]\([^)]+\))(\s*·\s*\[[^\]]+\]\([^)]+\))*', text)
            if links:  # línea final solo de enlaces → botones
                items = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', text)
                cls = ['btn-hero-online', 'btn-hero-secondary']
                out.append('<div class="art-cta">' + ''.join(
                    f'<a href="{u.replace("&", "&amp;")}" class="{cls[min(i, 1)]}">{e(t)}</a>' for i, (t, u) in enumerate(items)) + '</div>')
            elif text.startswith('*') and text.endswith('*') and not text.startswith('**'):
                out.append(f'<p class="art-notice">{inline(text[1:-1])}</p>')
            else:
                out.append(f'<p>{inline(text)}</p>')
            para = []
        if lst:
            tag, items = lst
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(i)}</li>' for i in items) + f'</{tag}>')
            lst = None
    for line in md.split('\n'):
        s = line.strip()
        if not s:
            flush(); continue
        m = re.match(r'(#{1,3}) (.*)', s)
        if m:
            flush(); n = len(m.group(1))
            out.append(f'<h{n}>{inline(m.group(2))}</h{n}>'); continue
        if s.startswith('> '):
            flush(); out.append(f'<blockquote><p>{inline(s[2:])}</p></blockquote>'); continue
        m = re.match(r'(- |\d+\. )(.*)', s)
        if m:
            if para: flush()
            tag = 'ul' if m.group(1) == '- ' else 'ol'
            if not lst or lst[0] != tag:
                flush(); lst = (tag, [])
            lst[1].append(m.group(2)); continue
        if lst: flush()
        para.append(s)
    flush()
    return '\n'.join(out)


def meta(md, key):
    m = re.search(rf'^{re.escape(key)}:\s*(.+?)\s*$', md, re.M)
    return m.group(1).strip() if m else None


head_end = tpl.index('</head>')
header_end = tpl.index('</header>') + len('</header>')
footer_start = tpl.index('<footer>')
base_head = '\n'.join(l for l in tpl[:head_end].split('\n')
                      if not re.search(r'<meta (property="og:|name="twitter:)|<title>|name="description"|rel="canonical"', l))
# Las páginas viven en /articles/: <base href="/"> mantiene las rutas relativas de la plantilla
base_head = base_head.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n    <base href="/">', 1)
assert '<base href="/">' in base_head


def page(path, title, desc, og_type, ld, body):
    url = f'{SITE}/{path}'
    head = base_head + f'''    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}">
    <link rel="canonical" href="{url}">
    <meta property="og:type" content="{og_type}">
    <meta property="og:site_name" content="ICI">
    <meta property="og:title" content="{e(title)}">
    <meta property="og:description" content="{e(desc)}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{SITE}/assets/og-supplements-course.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
    </script>
'''
    out = head + '</head>\n' + tpl[head_end + len('</head>\n'):header_end] + '\n<main id="main">\n' + body + '</main>\n' + tpl[footer_start - 4:]
    f = repo / path / 'index.html' if path.endswith('/') else repo / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out, encoding='utf-8', newline='\n')
    print('ok', f.relative_to(repo), len(out))


pretty = datetime.date.fromisoformat(DATE).strftime('%B %-d, %Y') if sys.platform != 'win32' else \
    datetime.date.fromisoformat(DATE).strftime('%B %#d, %Y')
arts = []
for slug in ORDER:
    md = (repo / 'articulos-borrador' / f'{slug}.md').read_text(encoding='utf-8')
    head_c = md[:md.index('-->')]
    assert f'/articles/{slug}.html' in head_c, slug
    title = meta(head_c, '<title>'); title = re.sub(r'\s{2,}\(.*$', '', title).strip()
    desc = meta(head_c, 'meta description')
    content = md[md.index('-->') + 3:].strip()
    h1 = re.match(r'# (.+)', content).group(1)
    lead = re.search(r'\n\n([^#*\n][^\n]+)\n', content).group(1)
    path = f'articles/{slug}.html'
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
          "url": f'{SITE}/{path}', "inLanguage": "en", "datePublished": DATE, "dateModified": DATE,
          "image": f'{SITE}/assets/og-supplements-course.jpg',
          "author": {"@id": f'{SITE}/#organization'}, "publisher": {"@id": f'{SITE}/#organization'},
          "mainEntityOfPage": f'{SITE}/{path}'}
    body = f'''
    <!-- Artículo generado de articulos-borrador/{slug}.md con tools/gen_articles.py -->
    <article class="art">
        <div class="container art-wrap">
            <p class="art-kicker"><a href="articles/">Articles</a> · <time datetime="{DATE}">{pretty}</time></p>
{md_to_html(content)}
        </div>
    </article>
'''
    page(path, title, desc, 'article', ld, body)
    arts.append((slug, h1, lead))

items = '\n'.join(f'''                <li class="art-card">
                    <h2><a href="articles/{s}.html">{inline(h)}</a></h2>
                    <p>{inline(l)}</p>
                    <a href="articles/{s}.html" class="home-oc-more">Read the article<span class="sr-only">: {e(h)}</span> →</a>
                </li>''' for s, h, l in arts)
idx_title = 'Articles on Supplements and Training | ICI'
idx_desc = 'Free, plain-English articles from ICI on supplements and training. Educational only.'
idx_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": idx_title, "description": idx_desc,
          "url": f'{SITE}/articles/', "publisher": {"@id": f'{SITE}/#organization'},
          "hasPart": [{"@type": "Article", "headline": h, "url": f'{SITE}/articles/{s}.html'} for s, h, _ in arts]}
page('articles/', idx_title, idx_desc, 'website', idx_ld, f'''
    <section class="art">
        <div class="container art-wrap">
            <h1>Articles</h1>
            <p class="art-notice">These articles are educational. They do not replace advice from a physician or a registered dietitian.</p>
            <ul class="art-list">
{items}
            </ul>
        </div>
    </section>
''')
