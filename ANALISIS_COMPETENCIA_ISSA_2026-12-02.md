# Análisis de competencia: ISSA (sección en español) contra certifyyourfuture.org

Documento interno del agente web, del 2026-12-02. Revisé en vivo:
- Página analizada: https://www.issaonline.com/collections/espanol y una ficha de curso, la de «Entrenador de Fuerza y Acondicionamiento», que es lo más parecido a nuestro «Train With a Plan».
- Vistas: escritorio a 1366 px y celular a 375 px.
- Para comparar usé lo que tenemos en vivo hoy: portada, online-course, las 5 páginas presenciales y Our Story.

No copio textos ni diseño de ISSA. Lo que sigue son patrones de experiencia que conviene adaptar con contenido propio y sin promesas que ICI no pueda cumplir.

---

## 1. ¿Es 100 % responsive?

| | ISSA (español) | ICI |
|---|---|---|
| Sin desplazamiento lateral a 375 px | ✔ | ✔ (verificado en las 9 páginas) |
| Menú en celular | Hamburguesa con iconos de teléfono, cuenta y carrito | Hamburguesa, con el botón «Online Course» siempre visible |
| Catálogo en celular | Las tarjetas cambian a **lista compacta** (foto pequeña, nombre y precio) y los filtros se deslizan de lado | Tarjetas grandes en una columna; no hay catálogo ni filtros |
| Botón fijo de compra en celular | ✔ «Opciones de Pago», fijo abajo en la ficha | ✖ |
| Ayuda flotante | ✔ «Ayuda para elegir» y chat en vivo | ✖ (WhatsApp solo en el encabezado) |
| Defectos que encontré | El chat flotante **tapa** texto y botones en celular. La ficha muestra **caracteres rotos** en la primera viñeta (error de codificación). El menú de escritorio está en inglés dentro de la sección en español. | Ninguno visual. Las páginas presenciales tienen poco contenido. |

**Conclusión:** los dos sitios son responsive. ISSA está más trabajado para vender desde el celular (lista compacta, botón de pago fijo, ayuda flotante), pero tiene errores de acabado. El nuestro está limpio y le faltan esos tres elementos.

---

## 2. Contenido que ellos tienen y nosotros no

### En la página de catálogo
| Elemento de ISSA | ¿Lo tenemos? | Nota para ICI |
|---|---|---|
| **Precio visible** en cada tarjeta: pago único y mensualidad, precio tachado con «Ahorra X %», y «Empieza hoy por $1» | ✖ No hay precios | Es el hueco más grande. Depende de la decisión de precios de Claudio, que sigue pendiente. |
| **Planes de pago mensuales** (12–18 meses, 0 % de interés) | ✖ | Stripe permite pagos a plazos o suscripción. Hay que decidir la política. |
| **Catálogo con filtros** por categoría (Entrenamiento, Nutrición, Bienestar, Especializaciones, Paquetes) y orden por precio o popularidad | ✖ | Con 1 curso en línea y 4 presenciales todavía no hace falta. Sirve cuando haya más cursos, por ejemplo el de suplementación. |
| **Comparador** (casilla «Comparar» en cada tarjeta) | ✖ | Útil más adelante. Hoy basta una tabla simple «Online vs In-person». |
| Bloque «**¿Curso individual o paquete?**» que explica la diferencia | ✖ | Aplica a nuestro paquete Movement Coach. |
| **Preguntas frecuentes en el catálogo**, con datos estructurados para Google | Parcial: solo en online-course | Agregar FAQ a la portada o a in-person. |
| **Asesor por teléfono** con número visible y bloque «¿Aún no decides?» en medio del catálogo | Parcial: WhatsApp en el menú y quiz «Ask an Advisor» | Tenemos el quiz, que ellos no tienen en esta página. Falta poner el WhatsApp a la vista en medio del contenido. |
| **CEUs** (créditos de educación continua) en cada curso | ✖ | Solo si ICI llega a tener un proveedor aprobado. **No inventarlo.** |
| Franja de confianza: «23k+ Partner Locations · NCCA Accredited Exam · Job Guarantee» | ✖ | ICI **no tiene** nada de eso: no se copia. Nuestra franja equivalente y verdadera sería: «Watch the first lesson free · Self-paced, on any device · Certificate of Completion». |
| Enlace a la versión en otro idioma («In English» / «Prefer English?») | ✖ | Ver decisión 4 sobre una versión en español. |

### En la ficha del curso
| Elemento de ISSA | ¿Lo tenemos en online-course.html? |
|---|---|
| «Lo que aprenderás» | ✔ Sí, y más detallado |
| Proceso en pasos (inscríbete → aprueba el examen → recibe tu certificado) | ✖ Sería fácil agregar «How it works» en 3 pasos |
| Selector de pago (mensual o único) junto al botón | ✖ No hay precio |
| Garantía de reembolso | ✖ Depende de la política de reembolsos, que está pendiente |
| Logos de «marcas que confían» | ✖ No se agrega hasta tener alianzas reales |
| Bolsa de empleo o red de empleadores | ✖ No aplica |
| **Temario completo con lecciones** | **✔ Nosotros sí, ellos no** |
| **Lección gratis sin cuenta** | **✔ Nosotros sí, ellos no** |
| **Preguntas frecuentes en la ficha** | **✔ Nosotros sí, ellos no** |
| **Aclaración honesta del tipo de certificado** | **✔ Nosotros sí.** Ellos dicen «certificación» y al final «Certificado de finalización». |

### En todo el sitio
- Chat en vivo, número de teléfono gratuito y dirección física en el pie. Nosotros tenemos WhatsApp, correo y «Texas, USA», sin dirección.
- Página de reseñas («Reviews»). Nosotros no tenemos ninguna, y no se inventan.
- Recursos gratuitos para atraer visitas desde Google: blog, calculadora de IMC, videos de ejercicios, «How to become a personal trainer». Nosotros no tenemos contenido de este tipo.
- Programa de referidos y de afiliados.
- Validación pública de certificados («Certification Validation»). **Esto sí lo podemos hacer:** el portal ya genera el PDF, y se podría agregar una página para verificar un folio.

---

## 3. Experiencia de usuario: recorrido hasta pagar

| Paso | ISSA | ICI |
|---|---|---|
| Entender la oferta | Inmediato: 3 beneficios en una franja y luego el catálogo con precios | La portada mezcla «coaching», el curso en línea y lo presencial. Se entiende, pero toma más lectura. |
| Elegir | Filtros, comparador, bloque «¿individual o paquete?», asesor y chat | Quiz «Ask an Advisor» de 7 pasos y WhatsApp |
| Ver el precio | En la tarjeta, sin hacer clic | **No hay precio en ningún lado** |
| Probar antes de pagar | ✖ No hay prueba gratis | **✔ Lección gratis sin cuenta**: nuestra mejor ventaja |
| Pagar | Ficha → «Inscríbete Ahora» → carrito de Shopify. 2–3 pasos y botón fijo en celular. | Online: online-course → «Enroll now» → portal (Google → datos → pago). Presencial: **no hay forma de inscribirse**. |
| Pedir ayuda | Chat en vivo, teléfono y botón flotante | WhatsApp en el menú; el quiz promete respuesta por correo |
| Cosas que molestan | Chat que tapa contenido, banner de cookies, mezcla de inglés y español, caracteres rotos | Falta de precio; lo presencial no lleva a ningún lado |

**Lo que hacemos mejor que ISSA:** lección gratis sin registro, temario completo, preguntas frecuentes en la ficha, sitio más limpio y rápido, sin texto roto, y honestidad sobre el tipo de certificado.

**Lo que ISSA hace mejor:** precio visible con mensualidades, botón de compra siempre a la mano en celular, ayuda inmediata (chat y teléfono) y señales de confianza: dirección, reseñas, garantía.

---

## 4. Propuestas para ICI, priorizadas y sin inventar nada

| # | Propuesta | Impacto | Esfuerzo | Depende de |
|---|---|---|---|---|
| 1 | **Precio visible** en la portada, online-course y el portal, con pago único y, si se decide, mensualidades | Muy alto | Bajo, cuando esté decidido | Claudio (precio) |
| 2 | **Botón fijo «Watch a free lesson / Enroll» abajo en celular** en online-course | Alto | 1 h | Agente web |
| 3 | **Franja de 3 beneficios reales** bajo el hero: «First lesson free · Self-paced on any device · Certificate of Completion» | Alto | 30 min | Director (texto) |
| 4 | **«How it works» en 3 pasos** en online-course: Watch free → Enroll → Pass the final assessment and get your Certificate of Completion | Medio-alto | 30 min | Director (texto) |
| 5 | **WhatsApp flotante** («Questions? Chat with us») que no tape botones en celular | Medio-alto | 1 h | Agente web |
| 6 | **Política de reembolso visible** junto a «Enroll now» | Alto | Bajo | Claudio (política) |
| 7 | **Inscripción presencial**: formulario «Reserve your seat» | Muy alto | 3–4 h | Etapa 4 |
| 8 | **Verificación pública de certificados** («Verify a certificate» con el folio) | Medio (confianza) | Medio | Director (portal) |
| 9 | **Reseñas reales** de los primeros alumnos, con permiso por escrito | Alto | Cuando haya alumnos | Claudio |
| 10 | **Contenido gratuito para Google**: artículos cortos como «RPE vs RIR», «Training in the Texas heat» o «How to build a 4-week block», derivados del curso | Alto a mediano plazo | Medio | Director (contenido) |
| 11 | **Catálogo con filtros y comparador** cuando haya 3 o más cursos en línea | Medio | Medio | Cuando salga el curso de suplementación |
| 12 | **Versión en español** del sitio: ISSA tiene una sección completa en español; el mercado hispano de Texas es grande | Alto | Alto | **Decisión de Claudio**, porque la regla actual es «lo del cliente en inglés» |

**Lo que NO conviene copiar:**
- «Job Guarantee», «NCCA Accredited», «23k+ Partner Locations», «más de 1 millón de entrenadores» y los logos de marcas: ICI no los tiene.
- Precios tachados con «Ahorra 69 %» sin un precio regular real: en EE. UU. eso puede considerarse publicidad engañosa (normas de la FTC sobre precios de referencia).
- El chat que tapa el contenido.
- Mezclar idiomas dentro de una misma página.
