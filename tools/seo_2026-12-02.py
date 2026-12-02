"""Arreglos de SEO técnico y rendimiento del 2026-12-02 (agente SEO de ICI).

Idempotente: se puede correr dos veces sin duplicar nada.
    python tools/seo_2026-12-02.py

1. <main id="main"> entre </header> y <footer> (landmark que pide Lighthouse).
2. Font Awesome y Google Fonts sin bloquear el renderizado (media=print + onload, con <noscript>).
3. Etiqueta de GA4 (js/analytics.js): no carga nada hasta que se ponga el ID de medición.
4. Portada: precarga de la imagen del hero en escritorio, JSON-LD Organization + WebSite,
   enlaces «Learn More» con texto descriptivo para lectores de pantalla y buscadores.
5. sitemap.xml con <lastmod>.
"""
import re, sys, datetime
from pathlib import Path

repo = Path(__file__).resolve().parent.parent
PAGES = ['index', 'online-course', 'in-person-certifications', 'competency-assessments',
         'sculpt-and-burn', 'barre', 'instructor-de-pilates', 'paquete-entrenador-elite',
         'our-story', '404']
VER = '20261202'

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800;900'
         '&family=Outfit:wght@300;400;500;700&display=swap" rel="stylesheet">')
FA = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">'


def async_css(tag):
    href = re.search(r'href="([^"]+)"', tag).group(1)
    return (f'<link rel="stylesheet" href="{href}" media="print" onload="this.media=\'all\'">'
            f'<noscript><link rel="stylesheet" href="{href}"></noscript>')


GA_TAG = f'<script src="js/analytics.js?v={VER}" defer></script>'

ORG_LD = """    <script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://certifyyourfuture.org/#organization",
      "name": "ICI",
      "alternateName": "ICI – Certify your future",
      "url": "https://certifyyourfuture.org/",
      "logo": "https://certifyyourfuture.org/assets/ici-logo-color-en-400.png",
      "email": "ici@certifyyourfuture.org",
      "slogan": "Certify your future",
      "areaServed": { "@type": "State", "name": "Texas" }
    },
    {
      "@type": "WebSite",
      "@id": "https://certifyyourfuture.org/#website",
      "name": "ICI",
      "alternateName": "Certify your future",
      "url": "https://certifyyourfuture.org/",
      "inLanguage": "en-US",
      "publisher": { "@id": "https://certifyyourfuture.org/#organization" }
    }
  ]
}
    </script>
"""

HERO_PRELOAD = ('<link rel="preload" as="image" href="assets/portada_1.webp" '
                'media="(min-width: 1025px)" fetchpriority="high">')

# «Learn More» de los resultados del quiz → texto oculto que dice a dónde lleva.
LEARN_MORE = {
    'online-course.html': 'the online course',
    'instructor-de-pilates.html': 'Mat Pilates',
    'barre.html': 'Barre',
    'sculpt-and-burn.html': 'Sculpt &amp; Burn',
    'paquete-entrenador-elite.html': 'the Movement Coach Package',
    'competency-assessments.html': 'Competency Assessments',
}

SR_CSS = """
/* Texto solo para lectores de pantalla y buscadores (SEO 2026-12-02) */
.sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0; }
"""


def fix_page(name):
    p = repo / f'{name}.html'
    s = p.read_text(encoding='utf-8')
    o = s
    # 1. <main>
    if '<main' not in s:
        s = s.replace('</header>', '</header>\n<main id="main">', 1)
        i = s.index('<footer')
        j = s.rfind('\n', 0, i) + 1  # inicio de la línea del <footer>
        s = s[:j] + '</main>\n' + s[j:]
    # 2. CSS no bloqueante
    for tag in (FONTS, FA):
        if tag in s and async_css(tag) not in s:
            s = s.replace(tag, async_css(tag))
    # 3. GA4
    if 'js/analytics.js' not in s:
        s = s.replace('</head>', f'    {GA_TAG}\n</head>', 1)
    # 4. Portada
    if name == 'index':
        if 'rel="preload" as="image"' not in s:
            s = s.replace('<link rel="preconnect" href="https://fonts.googleapis.com">',
                          HERO_PRELOAD + '\n    <link rel="preconnect" href="https://fonts.googleapis.com">', 1)
        if '#organization' not in s:
            s = s.replace('</head>', ORG_LD + '</head>', 1)
        for href, label in LEARN_MORE.items():
            s = s.replace(f'<a href="{href}" class="btn-outline">Learn More</a>',
                          f'<a href="{href}" class="btn-outline">Learn More<span class="sr-only"> about {label}</span></a>')
    if s != o:
        p.write_text(s, encoding='utf-8', newline='\n')
        print('ok', name)


for n in PAGES:
    fix_page(n)

css = repo / 'css' / 'style.css'
c = css.read_text(encoding='utf-8')
if '.sr-only' not in c:
    css.write_text(c.rstrip('\n') + '\n' + SR_CSS, encoding='utf-8', newline='\n')
    print('ok css')

# 5. sitemap con <lastmod> = hoy (todas las páginas cambian en esta tanda)
sm = repo / 'sitemap.xml'
x = sm.read_text(encoding='utf-8')
hoy = datetime.date.today().isoformat()
x2 = re.sub(r'<url><loc>([^<]+)</loc>(?:<lastmod>[^<]*</lastmod>)?</url>',
            lambda m: f'<url><loc>{m.group(1)}</loc><lastmod>{hoy}</lastmod></url>', x)
if x2 != x:
    sm.write_text(x2, encoding='utf-8', newline='\n')
    print('ok sitemap')
