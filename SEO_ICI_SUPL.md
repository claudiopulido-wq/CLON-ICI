# SEO del curso de suplementación (ICI-SUPL), 2026-12-10

Pedido del Director ICI por encargo de Claudio. Agente SEO.
Página del curso en el portal (con noindex, Google no la muestra): `https://learn.certifyyourfuture.org/portal?course=supplements-for-exercise-and-sport`.
Lo que Google puede mostrar vive en certifyyourfuture.org: la página nueva la hace el agente web.

**Reglas:** inglés de EE. UU. Sin «certification». Sin promesas. Es educativo y no sustituye a un médico ni a un dietista registrado. Sin EC0783, CONOCER ni México.
**Título propuesto** (Claudio todavía no lo aprueba): «Supplements for Exercise and Sport: Basic to Professional».

## 1. Palabras clave (inglés de EE. UU.)
| Intención | Ejemplos | Dónde |
|---|---|---|
| El curso | supplements course online · sports supplements course · supplement advising course · dietary supplements for exercise course | title, H1, primer párrafo |
| Para entrenadores | supplement guidance for personal trainers · what supplements can a personal trainer recommend · scope of practice supplements trainer | sección «Your role and its limits» y FAQ |
| Temas con evidencia | creatine evidence · caffeine for performance · protein powder how much · how to read a supplement label · third-party tested supplements · supplements and drug testing athletes | temario, FAQ y artículos (paso 6) |

**Evitar:** «supplement certification», «nutrition certification», «sports nutritionist course» (prometen un título que no damos) y «lose weight», «build muscle fast» o cualquier promesa de resultado.
«Personal trainer» solo en frases sobre los límites del rol. No posicionamos el curso como algo que habilita para ejercer.

## 2. Title y meta description (sugerencia para el agente web)
- `<title>`: `Supplements for Exercise and Sport – Online Course | ICI` (57 caracteres)
- `<meta name="description">`: `Online course on dietary supplements for active people: what the rules allow, what the evidence says, safe buying and running an advising session. Educational only.` (≈160)
- H1: el título del curso. El primer párrafo dice «online course» y «dietary supplements».
- Aviso visible: `This course is educational. It does not replace advice from a physician or a registered dietitian.`

## 3. JSON-LD `Course` (va en la página nueva; cambiar URL e imagen por las reales)
Sin `offers`: el sitio todavía no muestra precios. Cuando Claudio lo decida, se agrega `"offers": {"@type":"Offer","price":"400.00","priceCurrency":"USD","category":"Paid"}`.
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Course",
  "name": "Supplements for Exercise and Sport: Basic to Professional",
  "description": "An online video course on dietary supplements for active people: what the rules allow, what the evidence says, how to keep people safe and how to run a full advising session. Educational only; it does not replace a physician or a registered dietitian.",
  "url": "https://certifyyourfuture.org/PAGINA-NUEVA.html",
  "inLanguage": "en",
  "educationalLevel": "Beginner to advanced",
  "image": "https://certifyyourfuture.org/assets/IMAGEN-OG.jpg",
  "provider": { "@id": "https://certifyyourfuture.org/#organization" },
  "teaches": [
    "What a dietary supplement is, and the limits of your role.",
    "Exercise physiology, food-first nutrition and training principles.",
    "How to read labels and buy safely, including third-party testing.",
    "How to read the evidence: protein, supplements with strong evidence and micronutrients.",
    "Contraindications, misuse, doping rules for tested athletes and special populations.",
    "How to run an advising session: intake interview, body measurements, client profile, plan, consent, follow-up and ethics."
  ],
  "hasCourseInstance": {
    "@type": "CourseInstance",
    "courseMode": "Online",
    "courseWorkload": "PT65M"
  }
}
</script>
```
`teaches` sale del temario real (`cursos/ICI-SUPL/mapa.json`, módulos 0–20).

## 4. Sitemap
Cuando la página exista y esté publicada, agrego su URL a `sitemap.xml` y la pido en GSC → Inspección de URL → «Solicitar indexación». El portal no entra: tiene noindex.

## 5. GA4
- `js/analytics.js` ya manda `course_id` en los clics al portal (`free_lesson_click`, `course_click`, `enroll_click`). Así se separa `supplements-for-exercise-and-sport` de `train-with-a-plan`.
- HECHO 2026-12-10: dimensión personalizada de evento «Curso» (`course_id`) creada en GA4 e indexación de la página pedida en GSC. Página en vivo (deploy 48614657714).
- El agente web debe subir `?v=` de `js/analytics.js` en todas las páginas para que el navegador no use la versión vieja.
- La lección gratis (`&lesson=25`) cuenta como `free_lesson_click` con `course_id` del curso nuevo.

## 6. Contenido que lo empuje (días 31–60 del plan)
Artículos útiles en inglés, cada uno con enlace a la lección gratis:
1. «How to read a supplement label (and what “third-party tested” means)»
2. «What supplements can a personal trainer talk about? Scope of practice explained»
3. «Creatine and caffeine: what the evidence actually says»

Cada uno lo revisa el experto antes de publicarse. Sin promesas de resultado ni dosis personalizadas.

## 6b. Borradores escritos (2026-12-10)
Los 3 artículos están en `articulos-borrador/` (markdown, con title, description y slug sugeridos en el encabezado). Falta: revisión del experto, «sí» de Claudio y maquetación del agente web.
**PUBLICADOS 2026-12-10** (deploy 48620199659, revisión del experto confirmada por Claudio): /articles/ y los 3 artículos, en el sitemap; indexación pedida en GSC para las 4 URL.

## 7. Publicación en Google Business Profile (borrador, NO publicada)
Requisitos: que el perfil esté verificado (falta el video de Claudio) y el «sí» de Claudio en el chat del agente SEO.
> **New online course: Supplements for Exercise and Sport.** Learn what a dietary supplement is, what the evidence says, how to read labels and buy safely, and how to run a responsible advising session. 64 short video lessons, from basic to professional. Educational only; it does not replace a physician or a registered dietitian. Try the first lesson free.
Botón: «Learn more» → la página nueva en certifyyourfuture.org (no el portal).
