# Plan SEO de ICI en Texas: 90 días (dic 2026 – feb 2027)

**Aprobado por Claudio el 2026-12-02.** Detalle técnico en `SEO_AUDITORIA_2026-12-02.md`.
No pongo volúmenes de búsqueda ni metas de tráfico: no hay datos todavía. Los primeros 30 días son para medir; las metas se fijan con esos datos.

## Idea central
ICI vende dos cosas distintas y Google necesita una página fuerte para cada una:
1. **Curso en línea** (Train With a Plan): se vende en todo EE. UU. Compite por «online strength training course». No es un curso para ser entrenador: no lo posicionamos como «personal trainer course».
2. **Formación presencial** (Barre, Mat Pilates, Sculpt & Burn): es local. Solo posiciona donde haya clases reales, con fecha y sede.

## Palabras clave (inglés de EE. UU.)

| Grupo | Ejemplos | Página |
|---|---|---|
| Curso en línea | online strength and conditioning course · strength training course online · how to train with a plan · progressive overload / RPE / RIR explained | online-course + artículos |
| Presencial (solo con sede real) | barre instructor training [ciudad] TX · mat pilates instructor training [ciudad] · group fitness instructor training Texas | barre, pilates, sculpt, paquete |
| Marca | ICI certify your future · certifyyourfuture | portada |

**Español para hispanos de Texas:** propongo esperar. Primero medimos en GSC cuántas búsquedas en español llegan. Si hay demanda, una sola página «Curso de entrenamiento de fuerza en línea» con hreflang. Hoy la regla dice que lo del cliente va en inglés: decide Claudio.

**Páginas por ciudad:** **no** hacer Houston/Dallas/San Antonio/Austin vacías: Google las castiga como «doorway pages». Una página por ciudad solo cuando haya una edición presencial real ahí (fecha, sede, instructor). **McAllen / Rio Grande Valley sí tiene sustancia:** hay una edición presencial en junio de 2027 y la empresa está en Pharr. Esa es la primera (y por ahora la única) página local.

## Calendario

### Días 1–30: medir y corregir (esfuerzo bajo, impacto alto)
| # | Acción | Quién |
|---|---|---|
| 1 | Search Console (propiedad de dominio) + sitemap | Claudio crea, yo guío |
| 2 | GA4 con eventos de clic, quiz y lección gratis | Claudio crea, yo instalo |
| 3 | Publicar los arreglos técnicos ya hechos (LCP, `<main>`, datos estructurados) y medir PageSpeed otra vez | Yo, con el «sí» de Claudio |
| 4 | (Etapa 4, ya decidido) Los textos que prometen se quedan por ahora; no entran en este plan | — |
| 5 | H1 y title de la portada con lo que se vende | Director + Claudio |
| 6 | GA4 en el portal con `purchase` (para saber cuánto vende Google) | Director ICI |

### Días 31–60: contenido que Google pueda premiar
| # | Acción | Quién |
|---|---|---|
| 7 | Reescribir Barre, Pilates, Sculpt y paquete: qué se aprende, duración, requisitos, quién enseña, FAQ (≥ 400 palabras propias cada una) | Director con datos de Claudio |
| 8 | 3 artículos útiles en inglés que lleven al curso: «RPE and RIR explained», «Progressive overload for intermediate lifters», «Training safely in the Texas heat». Cada uno con enlace a la lección gratis | Director (texto) + revisión del entrenador |
| 9 | Precio visible y Refund Policy junto a «Enroll» (si Claudio ya decidió) | Claudio |
| 10 | Google Business Profile, **solo si hay un lugar en Pharr/McAllen donde se atiende gente** (o como negocio de área de servicio, sin mostrar domicilio). Es lo que más pesa para búsquedas locales en el Valle | Claudio (lo verifica Google por video) |

### Días 61–90: autoridad y local
| # | Acción | Quién |
|---|---|---|
| 11 | Enlaces reales: gimnasios y estudios aliados en Texas, cámaras de comercio locales (p. ej. del Rio Grande Valley), directorios de fitness de calidad. Nada de enlaces comprados | Claudio (contactos) + yo (lista) |
| 12 | Página «In-person training in McAllen / Rio Grande Valley»: edición de junio 2027 con fecha, sede, horario, qué se aprende, cómo apartar lugar y datos estructurados `Event`/`CourseInstance` | Director + Claudio (datos reales) |
| 13 | Revisar GSC: consultas con impresiones y pocos clics → ajustar titles y descriptions | Yo |
| 14 | Pedir reseñas a alumnos reales (en Google si hay perfil), con permiso. Nunca inventadas | Claudio |
| 15 | Informe de 90 días: impresiones, clics, lección gratis, inscripciones; decidir español y más ciudades | Yo |

## Lo que necesito para arrancar
1. Cuenta de Google de ICI para GSC y GA4 (propongo `ici@certifyyourfuture.org`).
2. «Sí» para poner el TXT en el DNS.
3. ¿Hay un lugar en Pharr/McAllen donde se atiende gente (para Google Business Profile)? ¿Ya hay sede para la edición de junio 2027?
4. «Sí» para publicar los arreglos técnicos.

**Aprobación de Claudio:** ☑ **Aprobado tal cual (2026-12-02).**

## Agregado 2026-12-10: curso de suplementación (ICI-SUPL)
Tercer pilar, de alcance nacional como el curso en línea: «supplements course online» y similares, sin «certification». Detalle (palabras clave, JSON-LD, GA4 por curso, artículos y publicación en GBP) en `SEO_ICI_SUPL.md`. La página la hace el agente web; publicar y publicar en GBP necesitan el «sí» de Claudio.
