/*
 * GA4 del sitio de ventas de ICI (propiedad propia de ICI, nunca de GES Académico).
 * Mientras GA_ID esté vacío, este archivo no carga nada ni pone cookies.
 * El ID de medición (G-XXXXXXXXXX) es público: se ve en el código de cualquier sitio con GA4.
 *
 * Eventos (se marcan como «eventos clave» en GA4):
 *   free_lesson_click  clic a una lección gratis del portal (&lesson=)
 *   enroll_click       clic a inscribirse (?enroll=)
 *   course_click       clic a la página del curso en el portal (?course= sin lesson)
 *   catalog_click      clic al catálogo del portal (/portal sin ?course=), botón «Online Courses»
 *   whatsapp_click     clic a wa.me
 *   email_click        clic a mailto:
 *   quiz_submit        el quiz «Ask an Advisor» se envió (lo dispara js/quiz.js con window.iciTrack)
 */
(function () {
  var GA_ID = 'G-5XEVNS58SX'; // GA4 de ICI: cuenta «ICI» (ici@certifyyourfuture.org), flujo «Sitio de ventas»

  window.iciTrack = function () {};
  if (!GA_ID || location.hostname !== 'certifyyourfuture.org') return;

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('js', new Date());
  gtag('config', GA_ID, { anonymize_ip: true });

  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
  document.head.appendChild(s);

  window.iciTrack = function (name, params) { gtag('event', name, params || {}); };

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    var p = { link_url: a.href, link_text: (a.textContent || '').trim().slice(0, 80), page: location.pathname };
    if (h.indexOf('learn.certifyyourfuture.org') !== -1) {
      // course_id = slug del curso (train-with-a-plan, supplements-for-exercise-and-sport…), para separar cursos en GA4
      var c = /[?&](?:course|enroll)=([^&#]+)/.exec(h);
      if (c) p.course_id = decodeURIComponent(c[1]);
      if (h.indexOf('lesson=') !== -1) window.iciTrack('free_lesson_click', p);
      else if (h.indexOf('enroll=') !== -1) window.iciTrack('enroll_click', p);
      else if (h.indexOf('course=') !== -1) window.iciTrack('course_click', p);
      else if (/\/portal\/?(?:[?#]|$)/.test(h)) window.iciTrack('catalog_click', p); // «Online Courses» del encabezado
    } else if (h.indexOf('wa.me/') !== -1) {
      window.iciTrack('whatsapp_click', p);
    } else if (h.indexOf('mailto:') === 0) {
      window.iciTrack('email_click', p);
    }
  }, true);
})();
