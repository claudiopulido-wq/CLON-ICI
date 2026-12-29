# Auditoría SEO de certifyyourfuture.org (2026-12-02)

Hecha por el agente SEO de ICI. Documento interno (no se publica: el deploy excluye los `.md`).
Base: el sitio en vivo (igual a `main`, commit `6bec778`), PageSpeed Insights móvil de la portada (2-dic, 14:22) y revisión del código.
Continúa la auditoría general del 25-nov (`AUDITORIA_2026-11-25.md`); aquí solo va lo de buscadores, medición y velocidad.

**Estado de los arreglos:** aplicados **en local, sin commit y sin publicar**. Publicar requiere el «sí» de Claudio (GitHub Action con aprobación en `production`, ver `DEPLOY.md`).

---

## 1. Resumen

| Tema | Estado | Nota |
|---|---|---|
| Indexable, https, sin www, 404 propia | ✔ En vivo | 301 de http y www → https://certifyyourfuture.org; 404 con noindex. |
| robots.txt y sitemap.xml | ✔ | 9 URLs. Ahora con `<lastmod>` (local). |
| Titles, descriptions, canonical, og: | ✔ Únicos en las 9 páginas | Ver 4.2 para mejorar las palabras clave. |
| H1 | ✔ Uno por página | El de la portada («STEP INTO COACHING») no dice qué se vende. Ver 4.1. |
| Datos estructurados | 🟠 → ✔ local | Había `Course` solo en online-course. Agregué `Organization` + `WebSite` en la portada. |
| Velocidad (móvil) | 🟠 Rendimiento 80 | **LCP 4,7 s** (meta < 2,5 s). FCP 1,7 s, TBT 0 ms, CLS 0, Speed Index 4,0 s. |
| Lighthouse SEO / Accesibilidad / Prácticas | 92 / 98 / 100 | SEO: 6 enlaces «Learn More» sin texto descriptivo. Accesibilidad: falta `<main>`. Los dos, arreglados en local. |
| Analítica | 🟠 GA4 creado (G-5XEVNS58SX) | Etiqueta en commit local; recibe datos al publicar (sección 3). |
| Search Console | ✔ Verificado 2-dic (cuenta ici@) | Sitemap enviado, 9 páginas. Sección 2. |
| Datos de usuarios reales (CrUX) | Sin datos | Normal con poco tráfico. Las cifras de arriba son de laboratorio. |
| Textos que chocan con la regla de vocabulario | Se quedan hasta la etapa 4 (decisión de Claudio, 25-nov) | Sección 5, solo como lista para esa etapa. |

---

## 2. Google Search Console (lo hace Claudio; yo guío)

> **HECHO 2026-12-02.** Propiedad de dominio `sc-domain:certifyyourfuture.org` en la cuenta **ici@certifyyourfuture.org**, verificada por TXT (`google-site-verification=XstK3zx7…`, creado en SiteGround con el «sí» de Claudio; anotado en `infra/dns-…`). Sitemap enviado: «correcto», 9 páginas descubiertas. Claudio inició sesión en las cuentas; yo capturé el TXT, verifiqué y envié el sitemap. Los informes de Rendimiento e Indexación tardan 1–3 días en llenarse.

**Propiedad de dominio `certifyyourfuture.org`.** Cubre http/https, www y **learn.certifyyourfuture.org** en una sola propiedad. No hace falta una propiedad aparte para el portal.

1. **Cuenta:** una cuenta de Google de ICI, no la de GES. Recomiendo `ici@certifyyourfuture.org`, en un **perfil de Chrome aparte** (hoy el Chrome de Claudio tiene abierta la cuenta de GES con gesacademico.edu.mx y valentina-ai.mx; no se tocan). → **Decidido por Claudio (2026-12-02): `ici@certifyyourfuture.org` para GSC y GA4.**
2. En https://search.google.com/search-console → «Añadir propiedad» → **Dominio** → `certifyyourfuture.org`. Google da un TXT `google-site-verification=…`.
3. **DNS en SiteGround** (Site Tools → Domain → DNS Zone Editor → TXT): nombre `@` (o vacío), valor el TXT nuevo, TTL por defecto. **No borrar** el `google-site-verification=j2u9o3Ff…` que ya existe (es de Workspace).
   - Si antes se pasa el DNS a Cloudflare: el TXT nuevo debe ir en la lista de `infra/dns-certifyyourfuture-antes-cloudflare.md`.
4. «Verificar» (puede tardar de minutos a horas).
5. **Sitemaps** → enviar `https://certifyyourfuture.org/sitemap.xml`. Opcional: `https://learn.certifyyourfuture.org/sitemap.xml` (solo trae /legal; está bien así).
6. **Inspección de URL** → pedir indexación de `/` y `/online-course.html`.
7. Agregarme como fuente de datos: no hace falta; Claudio me pasa capturas o exporta el informe de Rendimiento cada 2 semanas.

**Portal (learn.):** su `robots.txt` bloquea todo salvo /legal, y las páginas de curso llevan noindex a propósito. Está bien mientras la página indexable del curso sea `online-course.html`. En GSC aparecerán como «Bloqueada por robots.txt»: es esperado, no es un error.

---

## 3. GA4

> **HECHO 2026-12-02** (con el «sí» de Claudio en cada paso): cuenta GA4 «ICI» en ici@certifyyourfuture.org (términos aceptados, país EE. UU.; sin compartir datos con «Productos y servicios de Google» ni «Recomendaciones»), propiedad `certifyyourfuture.org` (America/Chicago, USD; sector Empleo y educación; pequeña), flujo web «Sitio de ventas» (ID de flujo 16466124490, medición mejorada activa). **ID de medición `G-5XEVNS58SX`**, ya puesto en `js/analytics.js` (commit local). Empieza a recibir datos cuando se publique el sitio. Conservación de datos de eventos y usuarios: **14 meses** (guardado). **Vinculado con Search Console** (sc-domain:certifyyourfuture.org ↔ flujo «Sitio de ventas»). Falta marcar los eventos clave cuando lleguen los primeros datos (la versión actual de GA4 no deja marcarlos antes).

### 3.1 Lo que hace Claudio (con la misma cuenta de ICI)
1. https://analytics.google.com → Administrar → **Crear cuenta** «ICI» (cuenta nueva, no dentro de la de GES).
2. Propiedad «certifyyourfuture.org» · zona horaria **(GMT-06:00) Central Time – Chicago** · moneda **USD** · sector Educación · empresa pequeña.
3. Flujo **Web**: `https://certifyyourfuture.org`, nombre «Sitio de ventas», medición mejorada activada.
4. Pasarme el **ID de medición** (`G-…`). No es secreto: aparece en el código de cualquier sitio.
5. Administrar → Recopilación de datos → **conservación 14 meses**.
6. Administrar → Vinculaciones → **Search Console** (cuando esté verificada).

### 3.2 Lo que ya dejé listo (local)
- `js/analytics.js`, cargado con `defer` en las 9 páginas y en la 404. **Con `GA_ID` vacío no carga nada ni pone cookies.** Solo se activa en `certifyyourfuture.org`, no en localhost.
- Eventos (para marcar como **eventos clave** en GA4):

| Evento | Cuándo |
|---|---|
| `free_lesson_click` | Clic a una lección gratis (`&lesson=`) |
| `enroll_click` | Clic a inscribirse (`?enroll=`) |
| `course_click` | Clic a la página del curso en el portal |
| `whatsapp_click` | Clic a wa.me |
| `email_click` | Clic a mailto: |
| `quiz_submit` | Se envió el quiz «Ask an Advisor». Solo manda el resultado (`quiz_result`), **nunca** nombre, correo ni teléfono. |

- Con el ID: pongo `GA_ID`, subo `?v=` y Claudio aprueba la publicación. Luego verifico en GA4 → Tiempo real.

### 3.3 Propuesta para el Director ICI (portal, no toqué código)
- Poner el **mismo** `G-…` en el portal (Next.js; el código de GES ya lee una variable de GA4). Mismo dominio raíz → la sesión se sigue de certifyyourfuture.org a learn. sin configurar nada más.
- Eventos en el portal: `sign_up` (paso 1), `begin_checkout` (paso 2), **`purchase`** con `value` 400 y `currency` USD tras el webhook de Stripe (mejor desde el servidor con Measurement Protocol; si no, en la página de éxito), `tutorial_complete` al terminar el curso.
- No mandar datos personales a GA4 (ni correo ni nombre en parámetros ni en URLs).

### 3.4 Privacidad
- La Privacy Policy (en el portal, borrador para el abogado) debe mencionar Google Analytics y cookies de medición. **Pendiente del Director/abogado.**
- Texas no exige banner de cookies; California (CCPA) pide aviso y opción de no participar. Propuesta: aviso en la Privacy Policy y, si se agregan Meta Pixel o Google Ads, banner con Consent Mode.

---

## 4. Contenido y palabras clave (página por página)

### 4.1 Portada
- **H1 «STEP INTO COACHING»**: no dice qué es ni dónde. Para Google y para la gente que llega, el H1 debe nombrar lo que se vende.
  Propuesta (decide Claudio): mantener «Step into coaching» como frase grande y agregar un subtítulo H1 o reescribir:
  «**Online Strength & Conditioning Course and In-Person Instructor Training in Texas**».
- «Competency Assessments Certifications» en el hero: ver sección 5.

### 4.2 Titles propuestos (≤ 60 caracteres, decide Claudio)

| Página | Hoy | Propuesta |
|---|---|---|
| / | ICI – Online Strength & Conditioning Course and In-Person Training (66) | Online Strength & Conditioning Course \| ICI Texas (49) |
| online-course | Train With a Plan: Online Strength & Conditioning Course \| ICI | Se queda (es la mejor página del sitio para SEO). |
| barre | Barre Certification \| ICI | «Barre Instructor Training in Texas \| ICI» *cuando haya fecha y sede reales*. Claudio decidió dejar «Certification» en los titles presenciales; lo vuelvo a poner sobre la mesa solo por la regla de vocabulario. |
| sculpt-and-burn / instructor-de-pilates / paquete | «… Certification \| ICI» | Igual que barre. |

### 4.3 Páginas delgadas
Barre, Sculpt & Burn, paquete y Competency tienen ~250–320 palabras **contando menú y pie**: contenido propio de unas 60–100. Google las trata como poco útiles. Hace falta texto real: qué se aprende, duración, requisitos, quién enseña, dónde y cuándo, preguntas frecuentes. Sin inventar: lo escribe el Director con datos de Claudio.

### 4.4 URLs en español
`instructor-de-pilates.html` y `paquete-entrenador-elite.html`. Cambiarlas a `mat-pilates-instructor-training.html` y `movement-coach-package.html` con 301 en `.htaccess`. Prioridad baja: hacerlo junto con la reescritura de esas páginas, no antes.

### 4.5 Otros
- 4 imágenes vienen de images.unsplash.com (3 en la portada, 1 en Pilates). Copiarlas a `assets/` en webp.
- Imágenes sin `width`/`height` (2–5 por página). CLS hoy es 0, así que es menor.

---

## 5. Textos que chocan con la regla de vocabulario (decisión ya tomada: se quedan hasta la etapa 4)

Claudio decidió el 25-nov que estas frases, las insignias y las páginas presenciales se quedan tal cual hasta la etapa 4. No las toqué ni reabro la decisión. Las dejo listadas solo para cuando llegue la etapa 4, porque en EE. UU. son riesgo de publicidad engañosa (FTC / Texas DTPA) y no ayudan al SEO.

| Dónde | Texto | Propuesta |
|---|---|---|
| Portada, quiz (Sculpt & Burn) | «International certification.» | Quitar. |
| Portada, quiz (Barre) | «Perfect addition to your fitness career.» | «Adds barre technique to the classes you already teach.» |
| Portada, quiz (paquete) | «Save compared to enrolling separately.» | Quitar hasta que haya precios. |
| Portada | «More than a certification, ICI is a pathway to professional success…» | Describir lo que se enseña, sin prometer éxito. |
| Megamenú (todas) y tarjeta | «Best Value» | Quitar hasta que haya precios. |
| Sculpt & Burn | «Career guidance after graduation» | Quitar o describir qué incluye de verdad. |
| In-person | «Become certified through our hands-on…» | «Learn through our hands-on, in-person programs.» |

---

## 6. Arreglos aplicados en local (2026-12-02)

Script idempotente `tools/seo_2026-12-02.py` (se puede volver a correr) más tres cambios a mano:

1. `<main id="main">` en las 9 páginas y la 404. `tools/gen_online_course.py` ahora también lo pone al regenerar online-course.
2. Google Fonts y Font Awesome **sin bloquear el renderizado** (`media="print"` + `onload`, con `<noscript>`). PageSpeed estimaba 900 ms de ahorro.
3. Portada: **precarga** de `assets/portada_1.webp` solo en escritorio (en celular esa imagen está oculta).
4. Portada: JSON-LD `Organization` + `WebSite` (nombre, logo, correo, lema, área: Texas). Sin domicilio ni teléfono hasta que Claudio los confirme.
5. Los 6 «Learn More» del quiz: texto oculto `about Barre`, etc. (para lectores de pantalla y para Google). Se ven igual.
6. `sitemap.xml` con `<lastmod>`.
7. `js/analytics.js` (apagado) + evento `quiz_submit` en `js/quiz.js`.
8. `?v=20261202` en `style.css` y `quiz.js`.

**Verificado** en un servidor local (escritorio y 375 px): JSON-LD válido, `<main>` presente, Font Awesome y fuentes cargan, sin desborde horizontal, sin errores en consola, GA4 no se carga sin ID.
**No verificado:** el efecto real en LCP. Se mide con PageSpeed después de publicar.

---

## 7. Lo que necesito de Claudio
1. **Cuenta de Google** para GSC y GA4 (propongo `ici@certifyyourfuture.org`).
2. Su «sí» para el **TXT en el DNS** (lo pone él en SiteGround o me dice que lo guíe paso a paso).
3. El **ID de GA4** (`G-…`) cuando cree la propiedad.
4. Su «sí» para **publicar** los arreglos de la sección 6.
5. ¿Hay **sede física** en Texas donde se atiende gente? (Sé que hay una edición presencial en McAllen en junio de 2027 y que International Certification Institute está en Pharr, TX.) Decide si conviene Google Business Profile.
6. Decisiones de texto de las secciones 4.1 y 4.2 (con el Director).

## Medición después de publicar (2026-12-03)
PageSpeed (laboratorio) de la portada ya publicada:
- **Móvil:** Rendimiento 76 (antes 80), Accesibilidad 100, Prácticas recomendadas 100, **SEO 100 (antes 92)**. FCP 0,9 s · LCP 6,3 s · TBT 30 ms · CLS 0.
- **Escritorio:** Rendimiento 92.
- El LCP en móvil es el fondo de `section.hero-issa`. Es una foto de Unsplash que solo se descubre desde el CSS y además queda tapada al 90 % por el amarillo. Arreglo local, **sin publicar**: precarga de esa imagen solo en pantallas ≤ 1024 px. Si después de publicar el LCP sigue alto, propongo quitar esa foto en móvil (casi no se ve); es un cambio de diseño, lo decide Claudio con el agente web.
- Las cifras de laboratorio varían ±5 puntos entre corridas; la señal que cuenta es la de usuarios reales en GSC, que tarda unas semanas.
- **Publicado 2026-12-03 (Run 47148309145).** Dos corridas en móvil después de publicar: 69 (FCP 2,6 s, LCP 6,5 s) y 80 (FCP 0,9 s, LCP 5,3 s). El laboratorio es muy ruidoso; la mejora es modesta. El siguiente paso con efecto real sería quitar la foto de fondo en móvil (decisión de diseño de Claudio).
- **GA4 recibiendo datos (2026-12-03):** ya llegaron page_view, first_visit, session_start, user_engagement y course_click. Esta versión de GA4 no deja crear un evento clave por nombre antes de que llegue. Los eventos clave (free_lesson_click, enroll_click, quiz_submit, whatsapp_click) se marcan con la estrella en Administrar → Eventos → Eventos recientes cuando aparezcan (tardan hasta 24 h después del primer clic real).

## Corte de métricas (2026-12-08)
**Search Console (dominio completo, datos al 6 dic):** 55 impresiones, 2 clics, CTR 3,6 %, posición media 20,2. Consultas: «sculpt certification» (4 impr., 1 clic), «sculpt certificacion», «physical activity disclaimer» (es del portal), «ici certificate», «instructor de pilates certificado». Páginas: sculpt-and-burn (21 impr., 1 clic), in-person-certifications (6 impr., 1 clic), portada (11 impr.). Indexación: 27 indexadas; 48 sin indexar, casi todas URL viejas del WordPress (25 en 404, p. ej. /home-custom/) y 5 redirecciones. Los 301 de http y www están bien y las canónicas apuntan a https sin www.
**GA4 (10 nov–7 dic; en la práctica desde el 3 dic):** 26 usuarios, 29 sesiones, 60 páginas vistas. Fuentes: directo 14, **certifyyourfuture.carrd.co 11** (sesiones con más interacción: 77 %, 30 s), Google orgánico 2, icifinalpayment.carrd.co 1, serpcraft.online 1 (spam). Páginas: portada 27, in-person 9, paquete 8, online-course 6, sculpt 4. Eventos: course_click 7, quiz_submit 1, form_start 1. **quiz_submit marcado como evento clave.** Aún sin free_lesson_click, enroll_click ni whatsapp_click.
**Lectura:** es muy pronto (5 días). Lo útil: Sculpt ya aparece en Google en inglés y español, y la página de Carrd trae el tráfico de más calidad.

## Corte de Search Console (2026-12-29; datos 2–27 dic)
545 impresiones (antes 55), 10 clics (antes 2), CTR 1,8 %, posición media 36,3; 89 consultas distintas.
- **Páginas:** online-course 225 impr. (0 clics) · sculpt-and-burn 49 impr./6 clics (+25 impr./1 clic en la versión http/www) · portada 36/2 · artículo de scope of practice 68 · supplements-course 37 · in-person 22/1 · artículo creatine 13 · barre 12 · competency 9 · pilates 9 · artículo de etiquetas 7.
- **Consultas con clic:** «sculpt certification» (9 impr., pos. 4,8) e «ici certification» (5 impr., pos. 8,2).
- **Volumen sin clics:** «ci training» 100 impr. (pos. 68, ruido), «training program» 26, «supplements training» 12 (pos. 50), «online strength and conditioning program» 10 (pos. 16), varias de creatina y cafeína y «can health coaches recommend supplements».
- **Barre:** 12 impr. de página; consultas «barre connect certification» (2), «barre intensity certification» (1) y «how to bare institute» (1). Muy por debajo de Sculpt.
- GA4 no cargó en este corte; se revisa en el siguiente.
