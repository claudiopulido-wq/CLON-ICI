document.addEventListener('DOMContentLoaded', () => {
    // Evita registrar los listeners dos veces si el script se incluye más de una vez
    if (window.__iciMainLoaded) return;
    window.__iciMainLoaded = true;

    // Debe coincidir con el breakpoint de navegación móvil en css/style.css
    const NAV_BREAKPOINT = 1150;
    const isMobileNav = () => window.innerWidth <= NAV_BREAKPOINT;

    // Scroll effect for navbar
    const header = document.querySelector('header');
    if (header) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                header.style.boxShadow = '0 4px 15px rgba(0,0,0,0.1)';
            } else {
                header.style.boxShadow = '0 2px 10px rgba(0,0,0,0.08)';
            }
        }, { passive: true });
    }

    // WhatsApp flotante y barra fija del curso (mejoras 2026-12-02):
    // se esconden cuando ya hay botones de contacto o de inscripción a la vista.
    const waFloat = document.querySelector('.wa-float');
    const ocBar = document.querySelector('.oc-bar');
    if ('IntersectionObserver' in window && (waFloat || ocBar)) {
        const floatHiders = document.querySelectorAll('#ask-advisor, footer, .oc-final');
        const barHiders = document.querySelectorAll('.oc-hero .oc-cta, .oc-final, footer');
        const inView = new Set();
        const any = (list) => [...list].some(el => inView.has(el));
        const update = () => {
            if (ocBar) {
                const on = !any(barHiders);
                ocBar.classList.toggle('is-on', on);
                document.body.classList.toggle('oc-bar-on', on);
            }
            if (waFloat) waFloat.classList.toggle('is-hidden', any(floatHiders));
        };
        const io = new IntersectionObserver((entries) => {
            entries.forEach(en => en.isIntersecting ? inView.add(en.target) : inView.delete(en.target));
            update();
        });
        new Set([...floatHiders, ...barHiders]).forEach(el => io.observe(el));
    }

    // Loops de video (video.lazy-loop): cargan y se reproducen solo cuando se ven en pantalla.
    // Sin movimiento si la persona pidió reducirlo, y sin descarga si activó el ahorro de datos.
    const loops = document.querySelectorAll('video.lazy-loop[data-src]');
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const saveData = navigator.connection && navigator.connection.saveData;
    if (loops.length && 'IntersectionObserver' in window && !reduce && !saveData) {
        const lo = new IntersectionObserver((entries) => {
            entries.forEach(({ target: v, isIntersecting }) => {
                if (isIntersecting) {
                    if (!v.src) v.src = v.dataset.src;
                    const p = v.play(); if (p && p.catch) p.catch(() => {});
                } else if (v.src) {
                    v.pause();
                }
            });
        }, { rootMargin: '200px 0px' });
        loops.forEach(v => lo.observe(v));
    }

    // Mobile Menu Toggle
    const mobileBtn = document.querySelector('.mobile-menu-btn');
    const navLinks = document.querySelector('.nav-links');
    if (!mobileBtn || !navLinks) return;
    const mobileIcon = mobileBtn.querySelector('i');

    // El botón es un <button> real: Enter y Espacio ya disparan el clic

    function setMenuOpen(open) {
        navLinks.classList.toggle('active', open);
        mobileIcon.classList.toggle('fa-bars', !open);
        mobileIcon.classList.toggle('fa-xmark', open);
        mobileBtn.setAttribute('aria-expanded', String(open));
        mobileBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    }

    mobileBtn.addEventListener('click', () => {
        setMenuOpen(!navLinks.classList.contains('active'));
    });

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && navLinks.classList.contains('active')) {
            setMenuOpen(false);
            mobileBtn.focus();
        }
    });

    // Al volver a escritorio, cerrar el menú móvil y los submenús abiertos
    window.addEventListener('resize', () => {
        if (!isMobileNav()) {
            setMenuOpen(false);
            document.querySelectorAll('.dropdown.active').forEach(d => d.classList.remove('active'));
        }
    });

    // Mobile Dropdown Toggle: solo el enlace principal abre/cierra el submenú
    const dropdowns = document.querySelectorAll('.dropdown');
    dropdowns.forEach(dropdown => {
        const trigger = dropdown.querySelector(':scope > a');
        if (!trigger) return;
        trigger.addEventListener('click', (e) => {
            if (trigger.getAttribute('href') === '#') {
                e.preventDefault();
            }
            if (isMobileNav()) {
                dropdown.classList.toggle('active');
            }
        });
    });
});
