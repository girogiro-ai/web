# Junta todas las pantallas en una sola página HTML navegable (ordenador y móvil).
import re
import gen, home, blocks
from gen import CSS, CTA_CSS
from home import HOME_CSS
from blocks import BLOCK_CSS, AIOS_CSS

ROUTE = {'Main.dc.html': 'inicio', 'Inicio-movil.dc.html': 'inicio'}
for sfx in ('escritorio', 'movil'):
    ROUTE.update({'AI-OS-%s.dc.html' % sfx: 'ai-os', 'Operaciones-%s.dc.html' % sfx: 'operaciones', 'Ventas-%s.dc.html' % sfx: 'ventas',
                  'Datos-%s.dc.html' % sfx: 'datos', 'Formacion-%s.dc.html' % sfx: 'formacion', 'Hablemos-%s.dc.html' % sfx: 'hablemos'})

def relink(html):
    def f(m):
        target = m.group(1)
        page, _, anchor = target.partition('#')
        if page in ROUTE:
            return 'href="#%s"' % (anchor or ROUTE[page])
        return m.group(0)
    return re.sub(r'href="([A-Za-z\-]+\.dc\.html(?:#[a-z]+)?)"', f, html)

pages = {}
extra_css = []
for m in (False, True):
    v = 'm' if m else 'd'
    pages[('inicio', v)] = home.body(m)
    pages[('ai-os', v)] = blocks.aios(m)
    dg, css = blocks.stops_page(m, 'ops', blocks.OPS); extra_css.append(css)
    pages[('operaciones', v)], _ = blocks.simple_page(m, 'ops', 'Operaciones y procesos', 'Procesos ordenados y tareas repetitivas automatizadas, para que la operación no dependa de la memoria de cada persona.', 'Qué incluye', 'El agente recorre tu operación de punta a punta: estos son los puntos donde la ordenamos y la automatizamos.', dg, css)
    dg, css = blocks.stops_page(m, 'ven', blocks.VEN, blocks.VEN_BASE); extra_css.append(css)
    pages[('ventas', v)], _ = blocks.simple_page(m, 'ven', 'Ventas, comercial y clientes', 'Seguimiento con contexto, propuestas sin empezar de cero y un CRM ordenado para no perder oportunidades ni clientes.', 'Qué incluye', 'El camino de cada cliente, del primer contacto a la cuenta que crece contigo, con un CRM ordenado como base.', dg, css)
    pages[('datos', v)], _ = blocks.simple_page(m, 'dat', 'Datos, visibilidad y control', 'Tableros y alertas para saber qué está pasando en tu negocio sin armar reportes a mano.', 'Qué incluye', 'De datos sueltos en varias herramientas a un tablero claro, con el agente vigilando por ti.', blocks.datos_diag(m), '')
    dg, css = blocks.formacion_diag(m); extra_css.append(css)
    pages[('formacion', v)], _ = blocks.simple_page(m, 'for', 'Formación y adopción', 'Formación práctica y acompañamiento para que tu equipo use la IA en su trabajo de cada día.', 'Qué incluye', 'De probar la IA a usarla cada día: el camino que hacemos junto a tu equipo.', dg, css)

# Los keyframes de móvil y de ordenador tienen el mismo nombre: los de móvil se renombran.
def mobile_css(css, name):
    return css.replace('@keyframes %s' % name, '@keyframes %sM' % name)

kf = {}
for key, name, mf, df in [('operaciones', 'ops', None, None), ('ventas', 'ven', None, None), ('formacion', 'frm', None, None)]:
    pass
# reconstruimos los keyframes por variante
ops_d = blocks.stops_page(False, 'ops', blocks.OPS)[1]; ops_m = blocks.stops_page(True, 'opsM', blocks.OPS)[1]
ven_d = blocks.stops_page(False, 'ven', blocks.VEN, blocks.VEN_BASE)[1]; ven_m = blocks.stops_page(True, 'venM', blocks.VEN, blocks.VEN_BASE)[1]
pages[('operaciones', 'm')] = blocks.simple_page(True, 'ops', 'Operaciones y procesos', 'Procesos ordenados y tareas repetitivas automatizadas, para que la operación no dependa de la memoria de cada persona.', 'Qué incluye', 'El agente recorre tu operación de punta a punta: estos son los puntos donde la ordenamos y la automatizamos.', blocks.stops_page(True, 'opsM', blocks.OPS)[0], '')[0]
pages[('ventas', 'm')] = blocks.simple_page(True, 'ven', 'Ventas, comercial y clientes', 'Seguimiento con contexto, propuestas sin empezar de cero y un CRM ordenado para no perder oportunidades ni clientes.', 'Qué incluye', 'El camino de cada cliente, del primer contacto a la cuenta que crece contigo, con un CRM ordenado como base.', blocks.stops_page(True, 'venM', blocks.VEN, blocks.VEN_BASE)[0], '')[0]
frm_d = blocks.formacion_diag(False)[1]
frm_m_html, frm_m_css = blocks.formacion_diag(True)
frm_m_css = frm_m_css.replace('@keyframes frm', '@keyframes frmM')
frm_m_html = frm_m_html.replace('animation: frm ', 'animation: frmM ').replace('animation: frmh ', 'animation: frmMh ').replace('animation: frml', 'animation: frmMl')
pages[('formacion', 'm')] = blocks.simple_page(True, 'for', 'Formación y adopción', 'Formación práctica y acompañamiento para que tu equipo use la IA en su trabajo de cada día.', 'Qué incluye', 'De probar la IA a usarla cada día: el camino que hacemos junto a tu equipo.', frm_m_html, '')[0]

all_css = CSS + HOME_CSS + BLOCK_CSS + AIOS_CSS + CTA_CSS + ops_d + ops_m + ven_d + ven_m + frm_d + frm_m_css
all_css = all_css.replace('max-width:600px', 'max-width:700px')
all_css = re.sub(r'@supports \(animation-timeline: view\(\)\)\{.*?\}\}\n', '', all_css)
all_css += r'''
:root{color-scheme:light}html{scroll-padding-top:96px}
.root{width:100%;min-height:100vh}
.heroGrid{grid-template-columns:minmax(0,980px) minmax(0,1fr)}.heroAg{font-size:clamp(170px,21vw,300px)}
.fit{transform-origin:0 0}
.menu{background:rgba(255,255,255,0.96) !important;position:absolute;right:0;top:calc(100% + 8px);display:none;flex-direction:column;padding:8px;min-width:220px}.menu.open{display:flex}.menu a{padding:14px 16px;text-decoration:none;font-size:16px;border-radius:8px}.menu a:hover{background:rgba(145,191,228,0.2)}.menu a.sub{padding:10px 16px 10px 32px;font-size:15px;color:#33353D}
dialog{border:0;padding:0;background:transparent;max-width:min(1040px,calc(100vw - 24px));width:100%;overflow:visible}dialog::backdrop{background:rgba(21,22,26,0.4);backdrop-filter:blur(4px)}
.mod{padding:40px 44px;background:rgba(255,255,255,0.88);box-sizing:border-box;max-height:calc(100vh - 40px);overflow:auto;container-type:inline-size}
.cal{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px}.cal button,.slot{border:0;border-radius:8px;font:inherit;font-size:14px;height:38px;cursor:pointer;background:rgba(145,191,228,0.28);color:#15161A}.cal button:disabled{background:transparent;color:#9A9CA3;cursor:default}.cal .on,.slot.on{background:#15161A;color:#fff}
.slot{height:44px;border:1px solid #CBCCD0;background:rgba(255,255,255,0.8)}.slot.on{border-color:#15161A}
.mgrid{display:grid;grid-template-columns:280px 150px minmax(0,1fr);gap:28px}.f label{display:block;font-size:13px;font-weight:500;margin-bottom:6px}.f input,.f textarea{width:100%;box-sizing:border-box;border:1px solid #CBCCD0;border-radius:8px;background:#fff;font:inherit;font-size:16px;padding:10px 14px}.f textarea{height:90px;resize:none}
@container (max-width:760px){.mod{padding:24px 18px}.mgrid{grid-template-columns:minmax(0,1fr)}.slots{display:grid !important;grid-template-columns:repeat(3,minmax(0,1fr))}}
:focus-visible{outline:2px solid #15161A;outline-offset:2px}
@container (max-width:700px){.heroGrid{grid-template-columns:minmax(0,1fr)}.heroAg{font-size:130px}}
'''

def tpl(key, v):
    return '<template id="p-%s-%s">%s</template>' % (key, v, relink(pages[(key, v)]))

templates = '\n'.join(tpl(k, v) for (k, v) in pages)

MODAL = '''<dialog id="hab" aria-label="Hablemos" style="max-width: min(560px, calc(100vw - 24px))"><div class="glass mod">
<button id="habX" aria-label="Cerrar" style="position: absolute; right: 14px; top: 14px; width: 44px; height: 44px; border: 1px solid #CBCCD0; border-radius: 8px; background: #fff; cursor: pointer; display: flex; align-items: center; justify-content: center"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#15161A" stroke-width="1.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"></path></svg></button>
<h2 class="h2" style="font-size: 36px">Hablemos</h2>
<p class="sub" style="margin: 8px 0 28px">Escríbenos por LinkedIn y cuéntanos qué te gustaría resolver. Te respondemos para buscar un momento.</p>
<div style="display: flex; flex-wrap: wrap; gap: 12px"><a class="btn" href="https://www.linkedin.com/in/claudiarobledo/" target="_blank" rel="noopener">Claudia en LinkedIn ↗</a><a class="btn" href="https://www.linkedin.com/in/florenciagorrini/" target="_blank" rel="noopener">Florencia en LinkedIn ↗</a></div>
</div></dialog>'''

SCRIPT = r'''<script>
{
const app = document.getElementById('app');
const PAGES = ['inicio', 'ai-os', 'operaciones', 'ventas', 'datos', 'formacion'];
const ANCH = ['servicios', 'metodo', 'equipo'];
let cur = null, curV = null;
const variant = () => (innerWidth <= 700 ? 'm' : 'd');
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
/* Pruebas de scroll en móvil: ?p=1 sin efectos de scroll, ?p=2 sin animaciones, ?p=3 todo lo anterior y sin sombras ni degradados, ?p=4 menú no fijo y sin recortes */
const P = new URLSearchParams(location.search).get('p') || '';
const NOJS = P === '1' || P === '3';
if (P === '2' || P === '3') document.head.insertAdjacentHTML('beforeend', '<style>*,*::before,*::after{animation:none !important;transition:none !important}.exitR,.roll{transform:none !important}</style>');
if (P === '4') document.head.insertAdjacentHTML('beforeend', '<style>header{position:relative !important;top:0 !important}.root{overflow-x:visible !important;isolation:auto !important}body{overflow-x:hidden}.pathBox,.box{zoom:1 !important}</style>');
if (P === '3') document.head.insertAdjacentHTML('beforeend', '<style>*{box-shadow:none !important;filter:none !important}.root{background:#F4F5F8 !important;container-type:normal !important}</style>');

function fit() {
  for (const el of app.querySelectorAll('.pathBox, .box')) {
    el.style.zoom = 1;
    const avail = el.parentElement.clientWidth - (parseFloat(getComputedStyle(el.parentElement).paddingLeft) || 0) - (parseFloat(getComputedStyle(el.parentElement).paddingRight) || 0);
    const nat = el.offsetWidth;
    el.style.zoom = nat > avail && avail > 0 ? (avail / nat).toFixed(4) : 1;
  }
}

function render(page) {
  const v = variant();
  if (page === cur && v === curV) return;
  cur = page; curV = v;
  app.innerHTML = '';
  app.appendChild(document.getElementById('p-' + page + '-' + v).content.cloneNode(true));
  const tg = app.querySelector('header button[aria-label="Abrir menú"]');
  if (tg) {
    const menu = document.createElement('nav');
    menu.className = 'glass menu';
    menu.innerHTML = '<a href="#servicios">Soluciones</a><a href="#ai-os" class="sub">AI Operating System</a><a href="#operaciones" class="sub">Operaciones</a><a href="#ventas" class="sub">Comercial</a><a href="#datos" class="sub">Datos</a><a href="#formacion" class="sub">Formación</a><a href="#metodo">Cómo trabajamos</a><a href="#equipo">Quiénes somos</a>';
    tg.parentElement.style.position = 'relative';
    tg.parentElement.appendChild(menu);
    tg.setAttribute('aria-expanded', 'false');
    tg.addEventListener('click', () => { const o = menu.classList.toggle('open'); tg.setAttribute('aria-expanded', String(o)); });
    menu.addEventListener('click', () => menu.classList.remove('open'));
  }
  fit();
  onScroll();
  if (!NOJS && 'IntersectionObserver' in window) {
    if (window._io) _io.disconnect();
    window._io = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('off', !e.isIntersecting)), { rootMargin: '200px 0px' });
    app.querySelectorAll('section, .track').forEach(el => _io.observe(el));
  }
}

function route() {
  const h = decodeURIComponent(location.hash.slice(1));
  if (h === 'hablemos') { openHab(); return; }
  if (PAGES.includes(h)) { render(h); scrollTo({ top: 0, behavior: 'instant' }); return; }
  render('inicio');
  if (ANCH.includes(h)) requestAnimationFrame(() => document.getElementById(h)?.scrollIntoView({ behavior: reduce.matches ? 'auto' : 'smooth' }));
  else if (!h) scrollTo({ top: 0, behavior: 'instant' });
}

function onScroll() {
  app.querySelectorAll('.roll:not(.go)').forEach(r => { if (r.getBoundingClientRect().top < innerHeight * 0.85) r.classList.add('go'); });
  const ex = app.querySelector('.exitR');
  if (!ex) return;
  if (reduce.matches) { ex.style.transform = ''; return; }
  const hero = ex.closest('section');
  const p = Math.min(1, Math.max(0, scrollY / (hero.offsetHeight * 0.8)));
  ex.style.transform = 'translateX(' + (p * 900) + 'px) rotate(' + (p * 60) + 'deg)';
}

let ticking = false;
if (!NOJS) addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { ticking = false; onScroll(); }); } }, { passive: true });
let lastW = innerWidth;
addEventListener('resize', () => {
  if (innerWidth === lastW) return; /* iPhone: la barra de Safari cambia el alto al hacer scroll; solo reaccionamos a cambios de ancho */
  lastW = innerWidth;
  if (variant() !== curV) { const page = cur; curV = null; render(page); } else fit();
});
addEventListener('hashchange', route);
document.addEventListener('click', e => {
  const a = e.target.closest('a[href="#hablemos"]');
  if (a) { e.preventDefault(); openHab(); }
});

/* Ventana Hablemos (provisional: LinkedIn) */
const dlg = document.getElementById('hab');
dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
document.getElementById('habX').addEventListener('click', () => dlg.close());
function openHab() {
  if (!dlg.open) dlg.showModal();
  if (location.hash === '#hablemos') history.replaceState(null, '', location.pathname + location.search);
  if (!cur) render('inicio');
}

route();
}
</script>'''

html = '''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Giro · Diseñamos e implementamos IA para empresas</title>
<meta name="description" content="Giro diseña e implementa soluciones de IA a medida para resolver problemas operativos y del día a día de las empresas, y acompaña al equipo hasta que las usa.">
<meta property="og:title" content="Giro · Diseñamos e implementamos IA para empresas">
<meta property="og:description" content="Giro diseña e implementa soluciones de IA a medida para resolver problemas operativos y del día a día de las empresas, y acompaña al equipo hasta que las usa.">
<meta property="og:url" content="https://girogiro.ai/">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta name="claude:search" content="Prototipo navegable de la web de Giro, una agencia de inteligencia artificial para empresas. Se puede recorrer la página de inicio, las páginas de cada bloque de servicios y la ventana para reservar una llamada, en ordenador y en móvil. Estilo claro de cristal translúcido con un pequeño personaje animado de dos ojos.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@400;500;600&display=swap" rel="stylesheet">
<style>''' + all_css + '''.roll{animation-play-state:paused}.roll.go{animation-play-state:running}@media (max-width:700px),(hover:none){body{overflow-x:hidden}.root{isolation:auto !important}.root>section,.root>footer{overflow-x:visible !important}.glass{backdrop-filter:none !important;-webkit-backdrop-filter:none !important;background:linear-gradient(135deg,rgba(255,255,255,0.92) 0%,rgba(255,255,255,0.78) 100%);box-shadow:inset 0 1px 1px rgba(255,255,255,0.95),0 6px 20px rgba(31,38,64,0.07)}header.glass{background:rgba(255,255,255,0.96)}.glass::before,.glass::after{display:none}.ag{backdrop-filter:none !important;-webkit-backdrop-filter:none !important;background:radial-gradient(circle at 32% 26%,#fff,rgba(250,251,253,0.96) 45%,rgba(240,244,249,0.96) 100%)}}.off,.off *{animation-play-state:paused !important}.exitR{will-change:transform}</style>
</head>
<body>
<div class="root" id="app"></div>
''' + templates + '\n' + MODAL + '\n' + SCRIPT + '\n</body>\n</html>\n'

import base64
logo = 'data:image/png;base64,' + base64.b64encode(open('/home/claude/giro-mockups/assets/giro-logo-negro.png', 'rb').read()).decode()
html = html.replace(gen.LOGO, logo)
for _u, _p in gen.PHOTOS.values():
    html = html.replace(_u, 'data:image/jpeg;base64,' + base64.b64encode(open(_p, 'rb').read()).decode())
open('/home/claude/giro-web/index.html', 'w', encoding='utf-8').write(html)
print(len(html))
