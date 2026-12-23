# Genera las pantallas del lienzo de Giro (ordenador y móvil) a partir de un solo marcado.
import os
OUT = '/home/claude/giro-mockups/project'
LOGO = '/_blob/70fa086dee58f1b344f0babb80f7c870'
PHOTOS = {'Claudia': ('/_blob/3a3e2fe187833bab19a159707bff1971', '/home/claude/giro-gen/foto-claudia.jpg'), 'Florencia': ('/_blob/d977516b8b9090a277b346ce287d69bd', '/home/claude/giro-gen/foto-florencia.jpg')}

CSS = r'''
body{margin:0;font-family:Inter,system-ui,sans-serif;color:#15161A}
a{color:#15161A}a:hover{color:#33353D}
h1,h2,h3{font-family:Outfit,sans-serif;font-weight:500;margin:0;letter-spacing:-0.01em}p{margin:0}ul{margin:0}
.root>section,.root>footer{overflow-x:clip}.root{container-type:inline-size;position:relative;isolation:isolate;box-sizing:border-box;background:radial-gradient(620px 460px at 88% 34%,rgba(145,191,228,0.20),rgba(145,191,228,0) 70%),radial-gradient(560px 420px at 6% 66%,rgba(145,191,228,0.14),rgba(145,191,228,0) 70%),linear-gradient(180deg,#FFFFFF 0%,#F4F5F8 15%,#FFFFFF 30%,#F4F5F8 45%,#FFFFFF 60%,#F4F5F8 75%,#FFFFFF 88%,#F4F5F8 100%)}
.glass{position:relative;isolation:isolate;background:linear-gradient(135deg,rgba(255,255,255,0.58) 0%,rgba(255,255,255,0.16) 50%,rgba(255,255,255,0.34) 100%);border:0;border-radius:8px;box-shadow:inset 0 1px 1px rgba(255,255,255,0.95),inset 0 0 26px rgba(255,255,255,0.38),0 10px 36px rgba(31,38,64,0.08),0 2px 8px rgba(31,38,64,0.04);backdrop-filter:blur(24px) saturate(210%) brightness(1.04);-webkit-backdrop-filter:blur(24px) saturate(210%) brightness(1.04)}
.glass::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:-1;background:linear-gradient(180deg,rgba(255,255,255,0.55) 0%,rgba(255,255,255,0) 32%),radial-gradient(120% 80% at 10% 0%,rgba(255,255,255,0.7),rgba(255,255,255,0) 55%)}
.glass::after{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;pointer-events:none;background:linear-gradient(135deg,#fff 0%,rgba(255,255,255,0.35) 35%,rgba(255,255,255,0.08) 60%,rgba(255,255,255,0.75) 100%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
.btn{display:inline-flex;align-items:center;justify-content:center;height:48px;padding:0 24px;border-radius:8px;background:#15161A;color:#fff;text-decoration:none;font-weight:500;font-size:15px}.btn:hover{background:#33353D;color:#fff}
.btn2{display:inline-flex;align-items:center;justify-content:center;height:48px;padding:0 24px;border-radius:8px;color:#15161A;text-decoration:none;font-weight:500;font-size:15px;border:1px solid #CBCCD0;background:rgba(255,255,255,0.6)}
.wrap{padding-left:80px;padding-right:80px}.sec{padding-top:120px;padding-bottom:120px}.line{border-top:0}
.h1{font-size:56px;line-height:1.08}.h2{font-size:44px;line-height:1.12}.sub{font-size:18px;line-height:1.6;color:#33353D;margin-top:16px}.tx{font-size:16px;line-height:1.6;color:#33353D}
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}.g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.mob{display:none}
.dd{position:relative}.ddm{display:none;position:absolute;left:-14px;top:100%;padding-top:10px;z-index:50}.dd:hover .ddm,.dd:focus-within .ddm{display:block}.ddm a:hover{background:rgba(145,191,228,0.22)}.ddm .glass{background:rgba(255,255,255,0.94)}
.ag{width:1em;height:1em;flex-shrink:0;position:relative;border-radius:50%;background:radial-gradient(circle at 32% 26%,rgba(255,255,255,0.95),rgba(255,255,255,0.35) 45%,rgba(255,255,255,0.55) 100%);border:1px solid rgba(255,255,255,0.9);box-shadow:inset 0 2px 2px #fff,inset 0 -0.05em 0.1em rgba(145,191,228,0.3),inset 0 0 0.12em rgba(255,255,255,0.5),0 0.07em 0.17em rgba(21,22,26,0.14);backdrop-filter:blur(14px) saturate(180%);-webkit-backdrop-filter:blur(14px) saturate(180%);display:flex;align-items:center;justify-content:center}
.eyes{display:flex;gap:0.17em;animation:look 7s ease-in-out infinite}.eye{display:block;width:0.1em;height:0.14em;background:#15161A;border-radius:50%;animation:blink 7s infinite}
@keyframes look{0%,10%{transform:translate(0,0)}16%,34%{transform:translate(-30%,0)}40%,52%{transform:translate(0,0)}58%,76%{transform:translate(0,-30%)}82%,100%{transform:translate(0,0)}}
@keyframes blink{0%,35%,37.5%,77%,79.5%,100%{transform:scaleY(1)}36.2%,78.2%{transform:scaleY(0.1)}}
.node{position:relative;font:inherit;color:#15161A}.det{display:block;font-size:12.5px;line-height:1.45;font-weight:400;color:#33353D;margin-top:4px}
.chip{display:flex;align-items:center;gap:10px;padding:12px 16px;font-size:15px;font-weight:500;text-align:left;width:100%;box-sizing:border-box}
.flow{stroke-dasharray:4 7;animation:flow 1.4s linear infinite}@keyframes flow{to{stroke-dashoffset:-22}}
.dot{width:8px;height:8px;border-radius:50%;background:#91BFE4;flex-shrink:0}
@container (max-width:600px){.wrap{padding-left:20px;padding-right:20px}.sec{padding-top:72px;padding-bottom:72px}.h1{font-size:32px;line-height:1.12}.h2{font-size:30px}.sub{font-size:16px}.tx{font-size:15px}.g2,.g3,.g4{grid-template-columns:minmax(0,1fr)}.g3{gap:28px}.dsk{display:none !important}.mob{display:block}}
@media (prefers-reduced-motion: reduce){*{animation:none !important}}
'''

def head(title):
    return ('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<title>' + title +
            '</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n'
            '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@400;500;600&display=swap" rel="stylesheet">\n<style>')

def page(title, width, height, body, extra_css=''):
    return (head(title) + CSS + extra_css + '</style>\n</helmet>\n'
            '<div class="root" style="width: %dpx; min-height: %dpx">\n' % (width, height) + body +
            '\n</div>\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":%d,"height":%d}}\'>\n'
            'class Component extends DCLogic {\n  renderVals() { return {}; }\n}\n</script>\n</body>\n</html>\n' % (width, height))

AGENT = lambda size: '<div class="ag" style="font-size: %dpx" role="img" aria-label="Agente de Giro"><div class="eyes"><i class="eye"></i><i class="eye"></i></div></div>' % size

def header(m, L, home_anchor=''):
    if not m:
        sub = ''.join('<a href="%s" style="display: block; padding: 12px 14px; border-radius: 8px; text-decoration: none">%s</a>' % (L[k], t) for k, t in [('aios', 'AI Operating System'), ('ops', 'Operaciones'), ('ven', 'Comercial'), ('dat', 'Datos'), ('for', 'Formación')])
        return ('<header class="glass" style="position: sticky; top: 16px; z-index: 40; display: flex; align-items: center; justify-content: space-between; margin: 16px 40px 0; padding: 12px 12px 12px 40px">\n'
                '<a href="%s"><img src="%s" alt="giro. Ir al inicio" style="height: 30px; width: auto; display: block; transform: translateY(3px)"></a>\n'
                '<nav style="display: flex; align-items: center; gap: 36px; font-size: 15px">'
                '<div class="dd"><a href="%s#servicios" style="text-decoration: none; display: inline-flex; align-items: center; gap: 6px; min-height: 44px">Soluciones <svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#15161A" stroke-width="2" stroke-linecap="round"><path d="M6 9l6 6 6-6"></path></svg></a>'
                '<div class="ddm"><div class="glass" style="padding: 8px; min-width: 220px">%s</div></div></div>'
                '<a href="%s#metodo" style="text-decoration: none">Cómo trabajamos</a><a href="%s#equipo" style="text-decoration: none">Quiénes somos</a>'
                '<a class="btn" href="%s" style="height: 42px; padding: 0 20px">Hablemos</a></nav>\n</header>\n') % (L['home'], LOGO, home_anchor, sub, home_anchor, home_anchor, L['hab'])
    return ('<header class="glass" style="position: sticky; top: 12px; z-index: 40; display: flex; align-items: center; justify-content: space-between; margin: 12px 12px 0; padding: 8px 8px 8px 16px">\n'
            '<a href="%s"><img src="%s" alt="giro. Ir al inicio" style="height: 24px; width: auto; display: block; transform: translateY(2px)"></a>\n'
            '<div style="display: flex; align-items: center; gap: 8px"><a class="btn" href="%s" style="height: 44px; padding: 0 16px; font-size: 14px">Hablemos</a>'
            '<button aria-label="Abrir menú" style="width: 44px; height: 44px; border: 1px solid #CBCCD0; border-radius: 8px; background: rgba(255,255,255,0.6); display: flex; align-items: center; justify-content: center"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#15161A" stroke-width="1.6" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"></path></svg></button></div>\n</header>\n') % (L['home'], LOGO, L['hab'])

def footer():
    return ('<footer class="wrap" style="padding-top: 32px; padding-bottom: 32px; display: flex; flex-wrap: wrap; gap: 16px 32px; align-items: center; justify-content: space-between; font-size: 14px; color: #33353D">\n'
            '<img src="%s" alt="giro." style="height: 22px; width: auto">\n'
            '<div style="display: flex; flex-wrap: wrap; gap: 16px 32px"><a href="https://www.linkedin.com/in/claudiarobledo/">LinkedIn Claudia</a><a href="https://www.linkedin.com/in/florenciagorrini/">LinkedIn Florencia</a><span>© 2026 Giro</span></div>\n</footer>') % LOGO

def cta(L):
    return ('<section class="wrap" style="padding-bottom: 96px">\n<div class="glass cta" style="padding: 64px 72px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px 48px">\n'
            '<div><h2 class="h2">¿Por dónde empezamos?</h2><p class="sub">Cuéntanos qué te gustaría resolver y te proponemos un primer paso.</p></div>\n'
            '<a class="btn" href="%s" style="height: 56px; padding: 0 32px; font-size: 16px">Hablemos</a>\n</div>\n</section>\n') % L['hab']

CTA_CSS = '@container (max-width:600px){.cta{padding:32px 24px !important}.cta .btn{width:100%}}'

def links(m):
    s = 'movil' if m else 'escritorio'
    return {'home': 'Inicio-movil.dc.html' if m else 'Main.dc.html', 'hab': 'Hablemos-%s.dc.html' % s,
            'aios': 'AI-OS-%s.dc.html' % s, 'ops': 'Operaciones-%s.dc.html' % s, 'ven': 'Ventas-%s.dc.html' % s,
            'dat': 'Datos-%s.dc.html' % s, 'for': 'Formacion-%s.dc.html' % s}

BLOCKS = [('aios', 'AI OS'), ('ops', 'Operaciones y procesos'), ('ven', 'Ventas, comercial y clientes'), ('dat', 'Datos, visibilidad y control'), ('for', 'Formación y adopción')]

def W(name, txt):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(txt)
