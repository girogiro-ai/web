import math
from gen import *

BLOCK_CSS = r'''
.grpGrid{display:grid;grid-template-columns:4fr 8fr;gap:56px;align-items:start}.h2s{font-size:34px;margin-top:6px}.pnum{font-family:Outfit,sans-serif;font-size:15px;color:#33353D}
.hint{font-size:13px;color:#33353D;margin-top:20px;display:flex;align-items:center;gap:8px}
.diag{padding:40px}.box{position:relative}.stop{position:absolute;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:Outfit,sans-serif;font-size:15px}
.pAg{position:absolute;left:0;top:0;offset-rotate:0deg;offset-anchor:center;z-index:3}
.lbl{position:absolute;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;text-align:center;gap:4px;background:none;border:0;padding:6px}
.lbl b{font-family:Outfit,sans-serif;font-weight:500;font-size:17px;line-height:1.25}.lbl small{font-size:13px;color:#33353D;line-height:1.4}
.others{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid #CBCCD0}.others a{padding:24px 20px;text-decoration:none;font-family:Outfit,sans-serif;font-size:19px;border-left:1px solid #CBCCD0}.others a:first-child{border-left:0;padding-left:0}
@container (max-width:600px){.grpGrid{grid-template-columns:minmax(0,1fr);gap:24px}.h2s{font-size:26px}.diag{padding:20px}.others{grid-template-columns:minmax(0,1fr)}.others a{border-left:0;border-bottom:1px solid #CBCCD0;padding:18px 0}}
'''

def tipnode(label, tip, cls='glass node chip', style='', small=''):
    det = '<span class="det">%s</span>' % tip if tip else ''
    return '<div class="%s" style="%s"><span style="display: block">%s%s</span></div>' % (cls, style, label, det)

def hint(m):
    return ''
    return '<p class="hint"><span class="dot"></span>%s</p>' % ('Toca cada pieza para ver el detalle.' if m else 'Pasa el ratón por cada pieza para ver el detalle.')

def keyframes(name, fracs, dur_note=None, hold=5.0, endpause=4.0, hop=20, n_lit=True):
    """Agente que recorre un camino parándose en cada fracción."""
    pts = [0.0] + list(fracs) + [1.0]
    gaps = [pts[i + 1] - pts[i] for i in range(len(pts) - 1)]
    move_total = 100 - hold * len(fracs) - endpause
    t = 0.0; a = ['0%{offset-distance:0%}']; holds = []
    for i, g in enumerate(gaps):
        t += move_total * g / sum(gaps)
        if i < len(fracs):
            t2 = t + hold
            a.append('%.2f%%,%.2f%%{offset-distance:%.2f%%}' % (t, t2, fracs[i] * 100)); holds.append((t, t2)); t = t2
    a.append('%.2f%%,100%%{offset-distance:100%%}' % t)
    css = '@keyframes %s{%s}' % (name, ''.join(a))
    flat = ','.join('%.2f%%,%.2f%%' % (h0 + 0.5, h1 - 0.5) for h0, h1 in holds)
    mid = ','.join('%.2f%%' % ((h0 + h1) / 2) for h0, h1 in holds)
    css += '@keyframes %sh{0%%,%s,100%%{transform:translateY(0)}%s{transform:translateY(-%dpx)}}' % (name, flat, mid, hop)
    for i, (h0, h1) in enumerate(holds):
        css += '@keyframes %sl%d{0%%,%.2f%%,%.2f%%,100%%{background:rgba(255,255,255,0.5)}%.2f%%,%.2f%%{background:rgba(145,191,228,0.5)}}' % (name, i, max(h0 - 1, 0), min(h1 + 1, 100), h0 + 0.5, h1 - 0.5)
    return css

def common_hero(m, L, title, kicker, lead):
    return ('<section class="wrap" style="padding-top: %s; padding-bottom: %s">' % (('32px', '56px') if m else ('56px', '96px')) +
            '<a href="%s#servicios" style="font-size: 15px; text-decoration: none; color: #33353D; display: inline-flex; align-items: center; min-height: 44px">← Volver a servicios</a>' % L['home'] +
            '<h1 class="h1" style="margin-top: %s">%s</h1>' % ('20px' if m else '36px', title) +
            ('<p style="font-family: Outfit, sans-serif; font-size: %s; color: #33353D; margin-top: 8px">%s</p>' % ('21px' if m else '28px', kicker) if kicker else '') +
            '<p class="sub" style="max-width: 760px; margin-top: 20px">%s</p></section>' % lead)

def tail(m, L, current):
    o = [cta(L),
         '<section class="wrap" style="padding-bottom: 80px"><p style="font-size: 12px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #33353D; margin-bottom: 12px">Otros bloques</p><div class="others">' +
         ''.join('<a href="%s">%s →</a>' % (L[k], t) for k, t in BLOCKS if k != current) + '</div></section>', footer()]
    return '\n'.join(o)

def grp(m, num, title, caption, diagram, first=False):
    return ('<section class="wrap sec line" style="padding-top: %s"><div class="grpGrid"><div><h2 class="h2s" data-n="%s">%s</h2>'
            '<div style="width: 40px; height: 3px; background: #91BFE4; margin: 18px 0"></div><p class="tx">%s</p>%s</div>'
            '<div class="glass diag">%s</div></div></section>') % ('56px' if m else '80px', num, title, caption, hint(m), diagram)

FOLDER = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#15161A" stroke-width="1.5" stroke-linejoin="round"><path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path></svg>'
LOCK = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#15161A" stroke-width="1.5" stroke-linecap="round"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path></svg>'
ARROW_D = '<svg aria-hidden="true" width="24" height="32" viewBox="0 0 24 32" fill="none" stroke="#9FA9AE" stroke-width="1.6" stroke-linecap="round"><path d="M12 2v26M5 21l7 7 7-7"></path></svg>'
ARROW_R = '<svg aria-hidden="true" width="32" height="24" viewBox="0 0 32 24" fill="none" stroke="#9FA9AE" stroke-width="1.6" stroke-linecap="round"><path d="M2 12h26M21 5l7 7-7 7"></path></svg>'

# ---------------- AI OS ----------------
SOURCES = ['Documentos', 'Presentaciones', 'CRM', 'Correos', 'Reuniones']
FOLDERS = ['Oferta', 'Clientes', 'Procesos', 'Equipo', 'Decisiones']
STEPS1 = [('Mapa del conocimiento', 'Hablamos con tu equipo y vemos dónde vive hoy la información.'),
          ('Estructura a medida', 'Ordenamos el AI OS según cómo opera tu empresa.'),
          ('Carga y migración', 'Reunimos lo que ya existe en una única fuente fiable.')]

def hub(agent_size=40):
    return ('<div class="glass" style="padding: 20px"><div style="display: flex; align-items: center; gap: 12px; margin-bottom: 14px">' + AGENT(agent_size) +
            '<div><div style="font-family: Outfit, sans-serif; font-size: 22px">AI OS</div><div style="font-size: 12px; color: #33353D">el cerebro de tu empresa</div></div></div>' +
            ''.join('<div style="display: flex; align-items: center; gap: 10px; padding: 8px 0; border-top: 1px solid #CBCCD0; font-size: 14px">%s%s</div>' % (FOLDER, f) for f in FOLDERS) + '</div>')

def steps_row(m, steps):
    if m:
        return '<div style="display: flex; flex-direction: column; align-items: center; gap: 6px; margin-top: 24px">' + ARROW_D.join(
            tipnode(t, tip) for i, (t, tip) in enumerate(steps)) + '</div>'
    return '<div style="display: flex; align-items: center; gap: 10px; margin-top: 32px">' + ARROW_R.join(
        '<div style="flex: 1; align-self: stretch">' + tipnode(t, tip, style='height: 100%') + '</div>' for i, (t, tip) in enumerate(steps)) + '</div>'

def d1(m):
    if m:
        return ('<div style="display: flex; flex-wrap: wrap; gap: 8px; justify-content: center">' +
                ''.join('<span class="glass" style="padding: 8px 12px; font-size: 13px">%s</span>' % s for s in SOURCES) +
                '</div><div style="display: flex; justify-content: center; margin: 12px 0">%s</div>%s%s' % (ARROW_D, hub(36), steps_row(m, STEPS1)))
    ys = [22, 86, 150, 214, 278]
    paths = ''.join('<path class="flow" d="M 0 %d C 130 %d 130 150 260 150" fill="none" stroke="#9FA9AE" stroke-width="1.5" vector-effect="non-scaling-stroke"></path>' % (y, y) for y in ys)
    return ('<div style="display: grid; grid-template-columns: 170px minmax(0, 1fr) 260px; align-items: center">' +
            '<div style="display: flex; flex-direction: column; gap: 20px">' + ''.join('<span class="glass" style="height: 44px; display: flex; align-items: center; padding: 0 14px; font-size: 14px; box-sizing: border-box">%s</span>' % s for s in SOURCES) + '</div>' +
            '<svg aria-hidden="true" viewBox="0 0 260 300" preserveAspectRatio="none" style="width: 100%%; height: 300px">%s</svg>' % paths + hub() + '</div>' + steps_row(m, STEPS1))

RING = [('Tus sistemas', '', 'Conectado a tu CRM, correo, calendario y reuniones.'),
        ('El agente propone', '', 'Recoge lo que pasa y propone los cambios.'),
        ('Una persona revisa', '', 'Nada entra sin que alguien lo valide.'),
        ('AI OS actualizado', '', 'Con historial para recuperar cualquier versión.')]
PERM = ('Permisos', '', 'Quién ve y cambia cada parte, persona o agente.')

def d2(m):
    if m:
        items = []
        for i, (t, s, tip) in enumerate(RING):
            lab = ('<span style="display: flex; align-items: center; gap: 10px">' + AGENT(30) + '<span>%s</span></span>' % t) if i == 1 else t
            items.append(tipnode(lab, tip, small=s))
        return ('<div style="display: flex; flex-direction: column; align-items: center; gap: 6px">' + ARROW_D.join(items) +
                '<p style="font-size: 13px; color: #33353D; margin: 10px 0 14px">↺ y vuelve a empezar</p>' +
                tipnode('<span style="display: flex; align-items: center; gap: 10px">%s%s</span>' % (LOCK, PERM[0]), PERM[2], small=PERM[1]) + '</div>')
    pos = [(368, 60), (616, 230), (368, 400), (120, 230)]
    nodes = ''.join(tipnode(t, tip, style='position: absolute; left: %dpx; top: %dpx; width: 200px; transform: translate(-50%%, -50%%); z-index: 4; justify-content: center; text-align: center' % (x, y), small=s) for (t, s, tip), (x, y) in zip(RING, pos))
    center = tipnode('<span style="display: flex; align-items: center; gap: 8px; justify-content: center">%s%s</span>' % (LOCK, PERM[0]), PERM[2], style='position: absolute; left: 368px; top: 230px; width: 170px; transform: translate(-50%, -50%); z-index: 4; justify-content: center; text-align: center', small=PERM[1])
    return ('<div class="box" style="width: 736px; height: 460px">'
            '<svg aria-hidden="true" width="736" height="460" style="position: absolute; inset: 0"><ellipse class="flow" cx="368" cy="230" rx="248" ry="170" fill="none" stroke="#9FA9AE" stroke-width="1.5"></ellipse></svg>'
            + nodes + center + '<div class="pAg" style="offset-path: path(\'M 368 60 A 248 170 0 1 1 367.99 60\'); animation: orbit 14s linear infinite">' + AGENT(46) + '</div></div>')

USES = [('Asistente de ventas', 'Responde con el conocimiento real de tu empresa.'),
        ('Asistente de operaciones', 'Resuelve las dudas del día a día al momento.'),
        ('Atención al cliente', 'Respuestas rápidas y con contexto.'),
        ('Propuestas e informes', 'Se generan con la información siempre al día.'),
        ('Nuevas personas', 'Todo lo que necesitan saber desde el primer día.'),
        ('Equipo formado', 'Usa el AI OS como punto de partida.')]

def bubble(text):
    return '<div class="glass" style="padding: 8px 12px; font-size: 13px; white-space: nowrap; animation: pop 4s ease-in-out infinite">%s</div>' % text

def hubc(size, agent):
    return ('<div class="glass" style="width: %dpx; height: %dpx; border-radius: 50%%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px">%s<div style="font-family: Outfit, sans-serif; font-size: 18px">AI OS</div></div>' % (size, size, AGENT(agent)))

def d3(m):
    if m:
        return ('<div style="display: flex; flex-direction: column; align-items: center; gap: 10px">' + bubble('¿Te preparo la propuesta?') + hubc(150, 52) + ARROW_D + '</div>'
                '<div class="g2" style="grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">' + ''.join(tipnode(t, tip, style='height: 100%; font-size: 14px') for t, tip in USES) + '</div>')
    pos = [(110, 70), (110, 230), (110, 390), (626, 70), (626, 230), (626, 390)]
    lines = ''.join('<line class="flow" x1="368" y1="230" x2="%d" y2="%d" stroke="#9FA9AE" stroke-width="1.5"></line>' % (x + (100 if x < 368 else -100), y) for x, y in pos)
    nodes = ''.join(tipnode(t, tip, style='position: absolute; left: %dpx; top: %dpx; width: 200px; transform: translate(-50%%, -50%%); z-index: 2; justify-content: center; text-align: center' % (x, y)) for (t, tip), (x, y) in zip(USES, pos))
    return ('<div class="box" style="width: 736px; height: 460px"><svg aria-hidden="true" width="736" height="460" style="position: absolute; inset: 0">%s</svg>%s'
            '<div style="position: absolute; left: 368px; top: 230px; transform: translate(-50%%, -50%%); z-index: 2">%s</div>'
            '<div style="position: absolute; left: 368px; top: 40px; transform: translateX(-50%%); z-index: 3">%s</div></div>') % (lines, nodes, hubc(170, 60), bubble('¿Te preparo la propuesta?'))

AIOS_CSS = '@keyframes orbit{to{offset-distance:100%}}@keyframes pop{0%,15%{opacity:0;transform:translateY(6px)}25%,85%{opacity:1;transform:translateY(0)}95%,100%{opacity:0}}'

def aios(m):
    L = links(m)
    o = [header(m, L, L['home']),
         common_hero(m, L, 'AI OS', 'AI Operating System. El cerebro de tu empresa.', 'Toda la información de tu empresa en un solo sitio, siempre actualizada, y agentes de IA que trabajan con ella. Es la base sobre la que tu equipo y tus herramientas de IA hacen su trabajo.'),
         grp(m, '01', 'Crear tu AI OS', 'Reunimos todo lo que sabe tu empresa y lo ordenamos en un solo sitio.', d1(m)),
         grp(m, '02', 'Mantenerlo vivo', 'Agentes que lo actualizan solos, con una persona que revisa cada cambio.', d2(m)),
         grp(m, '03', 'Usarlo en el día a día', 'Tu equipo y tus herramientas trabajan con la información real de la empresa.', d3(m)),
         tail(m, L, 'aios')]
    return '\n'.join(o)

# ---------------- camino con paradas (Operaciones, Ventas) ----------------
def stops_page(m, name, items, base=None):
    n = len(items)
    if m:
        h = n * 110
        fr = [(40 + 55 + i * 110) / (h + 80) for i in range(n)]
        css = keyframes(name, fr)
        o = ['<div class="box" style="width: 100%%; height: %dpx">' % h,
             '<svg aria-hidden="true" width="40" height="%d" style="position: absolute; left: 8px; top: 0; overflow: visible"><path d="M 20 -40 V %d" stroke="#9FA9AE" stroke-width="2" fill="none"></path></svg>' % (h, h + 40)]
        for i, (t, s, tip) in enumerate(items):
            y = 55 + i * 110
            o.append('<div class="glass stop" style="left: 0; top: %dpx; width: 56px; height: 56px; animation: %sl%d 18s infinite"></div>' % (y - 28, name, i))
            o.append(tipnode(t, tip, style='position: absolute; left: 72px; right: 0; width: auto; top: %dpx; transform: translateY(-50%%)' % y))
        o.append('<div class="pAg" style="offset-path: path(\'M 28 -40 V %d\'); animation: %s 18s ease-in-out infinite"><div style="animation: %sh 18s ease-in-out infinite">%s</div></div></div>' % (h + 40, name, name, AGENT(40)))
    else:
        W_, h = 1200, 300
        step = W_ / n
        xs = [step / 2 + i * step for i in range(n)]
        fr = [(x + 60) / (W_ + 120) for x in xs]
        css = keyframes(name, fr, hop=24)
        o = ['<div class="box" style="width: 1200px; height: %dpx">' % h,
             '<svg aria-hidden="true" width="1200" height="%d" style="position: absolute; inset: 0; overflow: visible"><path d="M -60 100 H 1260" stroke="#9FA9AE" stroke-width="2" fill="none"></path></svg>' % h]
        for i, ((t, s, tip), x) in enumerate(zip(items, xs)):
            o.append('<div class="glass stop" style="left: %dpx; top: 64px; width: 72px; height: 72px; animation: %sl%d 18s infinite"></div>' % (x - 36, name, i))
            o.append(tipnode('<b style="display: block; font-family: Outfit, sans-serif; font-weight: 500; font-size: 17px">%s</b>' % t, tip, cls='node lbl', style='left: %dpx; top: 150px; width: %dpx' % (x, step - 24)))
        o.append('<div class="pAg" style="offset-path: path(\'M -60 100 H 1260\'); animation: %s 18s ease-in-out infinite"><div style="animation: %sh 18s ease-in-out infinite">%s</div></div></div>' % (name, name, AGENT(52)))
    if base:
        o.append('<div style="margin-top: 16px">' + tipnode('<span style="display: block">%s</span>' % base[0], base[2], style='justify-content: center; text-align: center') + '</div>')
    return '\n'.join(o), css

OPS = [('Implementación de clientes', '', 'Etapas claras y automatizadas para cada cliente nuevo.'),
       ('Tareas repetitivas', '', 'Automatizamos lo que hoy se copia a mano entre áreas.'),
       ('Procesos y ritmo de trabajo', '', 'Reglas y etapas para operar con consistencia.'),
       ('Alertas operativas', '', 'Te avisamos cuando algo se sale de lo esperado.'),
       ('IA en recursos humanos', '', 'Selección y contratación de punta a punta.'),
       ('Integración tras una fusión', '', 'Equipos, sistemas y procesos en una sola forma de operar.')]

VEN = [('Prospecto', '', 'Siempre claro el siguiente paso con cada uno.'),
       ('Propuesta', '', 'Cotizaciones y presentaciones sin empezar de cero.'),
       ('Cuenta clave', '', 'Seguimiento cercano para retener y crecer.')]
VEN_BASE = ('CRM y pipeline ordenados', '', 'La base de todo el camino: refleja lo que de verdad pasa en ventas.')

def simple_page(m, key, title, lead, section_title, caption, diagram, css):
    L = links(m)
    o = [header(m, L, L['home']), common_hero(m, L, title, None, lead),
         '<section class="wrap sec line" style="padding-top: %s"><h2 class="h2s">%s</h2><p class="tx" style="margin-top: 10px; max-width: 720px">%s</p>%s<div class="glass diag" style="margin-top: 32px">%s</div></section>' % ('56px' if m else '80px', section_title, caption, hint(m), diagram),
         tail(m, L, key)]
    return '\n'.join(o), css

# ---------------- Datos ----------------
DSRC = ['CRM', 'Facturación', 'Operación', 'Reuniones']
TILES = [('Reportes y tableros', 'Qué pasa en operación, ventas y cuentas, sin reportes a mano.', 'bars'),
         ('Estado de cuenta y cobranza', 'Facturas pendientes y cuentas atrasadas, a tiempo.', 'rows'),
         ('Calidad de reuniones y entregas', 'Evaluación automática, sin revisarlo todo a mano.', 'checks')]

def tile_visual(kind):
    if kind == 'bars':
        return '<div style="display: flex; align-items: flex-end; gap: 6px; height: 64px">' + ''.join('<span style="flex: 1; height: %d%%; border-radius: 3px; background: %s"></span>' % (h, '#91BFE4' if i == 4 else '#CBCCD0') for i, h in enumerate([40, 55, 48, 70, 92, 66])) + '</div>'
    if kind == 'rows':
        return '<div style="display: flex; flex-direction: column; gap: 9px">' + ''.join('<div style="display: flex; align-items: center; gap: 8px"><span class="dot" style="background: %s"></span><span style="flex: 1; height: 8px; border-radius: 4px; background: #E3E5EA"></span><span style="width: 28px; height: 8px; border-radius: 4px; background: #CBCCD0"></span></div>' % c for c in ['#91BFE4', '#15161A', '#91BFE4', '#CBCCD0']) + '</div>'
    return '<div style="display: flex; gap: 8px">' + ''.join('<span style="width: 26px; height: 26px; border-radius: 50%%; border: 1px solid %s; display: flex; align-items: center; justify-content: center"><svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#15161A" stroke-width="2" stroke-linecap="round"><path d="%s"></path></svg></span>' % (('#CBCCD0', 'M5 12l5 5 9-10') if i != 3 else ('#15161A', 'M12 7v6M12 17h.01')) for i in range(5)) + '</div>'

def datos_diag(m):
    tiles = ''.join('<div class="glass" style="padding: 18px; font-size: 15px; font-weight: 500">%s<span class="det" style="margin-bottom: 14px">%s</span>%s</div>' % (t, tip, tile_visual(k)) for t, tip, k in TILES)
    board = ('<div class="glass" style="padding: %s; position: relative"><div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; margin-bottom: 16px; gap: 10px"><span style="font-family: Outfit, sans-serif; font-size: 20px">Tu tablero</span>'
             '<div style="display: flex; align-items: center; gap: 10px">%s%s</div></div><div style="%s">%s</div></div>') % ('14px' if m else '20px', '' if m else bubble('Algo se sale de lo esperado'), AGENT(40) if m else AGENT(44) + '', 'display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px' if not m else 'display: flex; flex-direction: column; gap: 12px', tiles)
    if m:
        return ('<div style="display: flex; flex-wrap: wrap; gap: 8px; justify-content: center">' + ''.join('<span class="glass" style="padding: 8px 12px; font-size: 13px">%s</span>' % s for s in DSRC) +
                '</div><div style="display: flex; justify-content: center; margin: 12px 0">%s</div>%s<div style="display: flex; justify-content: flex-end; margin-top: 10px">%s</div>' % (ARROW_D, board, bubble('Algo se sale de lo esperado')))
    ys = [40, 120, 200, 280]
    paths = ''.join('<path class="flow" d="M 0 %d C 70 %d 70 160 140 160" fill="none" stroke="#9FA9AE" stroke-width="1.5" vector-effect="non-scaling-stroke"></path>' % (y, y) for y in ys)
    return ('<div style="display: grid; grid-template-columns: 160px 140px minmax(0, 1fr); align-items: center">' +
            '<div style="display: flex; flex-direction: column; gap: 36px">' + ''.join('<span class="glass" style="height: 44px; display: flex; align-items: center; padding: 0 14px; font-size: 14px; box-sizing: border-box">%s</span>' % s for s in DSRC) + '</div>' +
            '<svg aria-hidden="true" viewBox="0 0 140 320" preserveAspectRatio="none" style="width: 100%%; height: 320px">%s</svg>' % paths + board + '</div>')

# ---------------- Formación ----------------
def bez(p0, c1, c2, p1, t):
    return tuple((1 - t) ** 3 * p0[k] + 3 * (1 - t) ** 2 * t * c1[k] + 3 * (1 - t) * t * t * c2[k] + t ** 3 * p1[k] for k in (0, 1))

def curve_points(segs, n=400):
    pts = []
    for s in segs:
        for i in range(n + 1):
            pts.append(bez(*s, i / n))
    d = [0]
    for i in range(1, len(pts)):
        d.append(d[-1] + math.dist(pts[i - 1], pts[i]))
    return pts, d

def at_frac(pts, d, f):
    target = f * d[-1]
    for i in range(len(d)):
        if d[i] >= target:
            return pts[i]
    return pts[-1]

FOR = [('Formación práctica', '', 'IA y Claude aplicados a tareas reales del equipo.'),
       ('Acompañamiento mano a mano', '', 'Hasta que forma parte de la rutina.'),
       ('Uso en el día a día', '', 'La IA en el trabajo de cada día, con resultados.')]

def formacion_diag(m):
    if m:
        W_, H = 270, 260
        segs = [((0, 230), (80, 230), (100, 200), (135, 130)), ((135, 130), (170, 60), (190, 30), (270, 30))]
        d_ = 'M 0 230 C 80 230 100 200 135 130 C 170 60 190 30 270 30'
        ag = 36
    else:
        W_, H = 1200, 360
        segs = [((0, 320), (320, 320), (420, 300), (600, 180)), ((600, 180), (780, 60), (880, 40), (1200, 40))]
        d_ = 'M 0 320 C 320 320 420 300 600 180 C 780 60 880 40 1200 40'
        ag = 52
    pts, dist = curve_points(segs)
    fr = [0.18, 0.5, 0.86]
    css = keyframes('frm', fr, hop=20)
    stops = [at_frac(pts, dist, f) for f in fr]
    sz = 44 if m else 64
    o = ['<div class="box" style="width: %dpx; height: %dpx; margin: 0 auto %dpx">' % (W_, H, 0 if m else 90),
         '<svg aria-hidden="true" width="%d" height="%d" style="position: absolute; inset: 0; overflow: visible"><path d="%s" stroke="#9FA9AE" stroke-width="2" fill="none"></path></svg>' % (W_, H, d_)]
    for i, (x, y) in enumerate(stops):
        o.append('<div class="glass stop" style="left: %dpx; top: %dpx; width: %dpx; height: %dpx; animation: frml%d 18s infinite"></div>' % (x - sz / 2, y - sz / 2, sz, sz, i))
        if not m:
            o.append(tipnode('<b style="display: block; font-family: Outfit, sans-serif; font-weight: 500; font-size: 17px">%s</b>' % FOR[i][0], FOR[i][2], cls='node lbl', style='left: %dpx; top: %dpx; width: 240px' % (x, y + 40)))
    o.append('<div class="pAg" style="offset-path: path(\'%s\'); animation: frm 18s ease-in-out infinite"><div style="animation: frmh 18s ease-in-out infinite">%s</div></div></div>' % (d_, AGENT(ag)))
    if m:
        o.append('<div style="display: flex; flex-direction: column; gap: 8px; margin-top: 24px">' + ''.join(tipnode(t, tip) for i, (t, s, tip) in enumerate(FOR)) + '</div>')
    return '\n'.join(o), css

def build_all(heights):
    out = {}
    for m in (False, True):
        sfx = 'movil' if m else 'escritorio'
        w = 390 if m else 1440
        out['AI-OS-%s.dc.html' % sfx] = page('Giro · AI OS (%s)' % ('móvil' if m else 'ordenador'), w, heights['aios'][m], aios(m), BLOCK_CSS + AIOS_CSS + CTA_CSS)
        dg, css = stops_page(m, 'ops', OPS)
        body, css = simple_page(m, 'ops', 'Operaciones y procesos', 'Procesos ordenados y tareas repetitivas automatizadas, para que la operación no dependa de la memoria de cada persona.', 'Qué incluye', 'El agente recorre tu operación de punta a punta: estos son los puntos donde la ordenamos y la automatizamos.', dg, css)
        out['Operaciones-%s.dc.html' % sfx] = page('Giro · Operaciones (%s)' % ('móvil' if m else 'ordenador'), w, heights['ops'][m], body, BLOCK_CSS + css + CTA_CSS)
        dg, css = stops_page(m, 'ven', VEN, VEN_BASE)
        body, css = simple_page(m, 'ven', 'Ventas, comercial y clientes', 'Seguimiento con contexto, propuestas sin empezar de cero y un CRM ordenado para no perder oportunidades ni clientes.', 'Qué incluye', 'El camino de cada cliente, del primer contacto a la cuenta que crece contigo, con un CRM ordenado como base.', dg, css)
        out['Ventas-%s.dc.html' % sfx] = page('Giro · Ventas (%s)' % ('móvil' if m else 'ordenador'), w, heights['ven'][m], body, BLOCK_CSS + css + CTA_CSS)
        body, css = simple_page(m, 'dat', 'Datos, visibilidad y control', 'Tableros y alertas para saber qué está pasando en tu negocio sin armar reportes a mano.', 'Qué incluye', 'De datos sueltos en varias herramientas a un tablero claro, con el agente vigilando por ti.', datos_diag(m), AIOS_CSS)
        out['Datos-%s.dc.html' % sfx] = page('Giro · Datos (%s)' % ('móvil' if m else 'ordenador'), w, heights['dat'][m], body, BLOCK_CSS + css + CTA_CSS)
        dg, css = formacion_diag(m)
        body, css = simple_page(m, 'for', 'Formación y adopción', 'Formación práctica y acompañamiento para que tu equipo use la IA en su trabajo de cada día.', 'Qué incluye', 'De probar la IA a usarla cada día: el camino que hacemos junto a tu equipo.', dg, css)
        out['Formacion-%s.dc.html' % sfx] = page('Giro · Formación (%s)' % ('móvil' if m else 'ordenador'), w, heights['for'][m], body, BLOCK_CSS + css + CTA_CSS)
    for k, v in out.items():
        W(k, v)
    return list(out)

if __name__ == '__main__':
    import json, sys
    H = json.loads(sys.argv[1])
    H = {k: {False: v[0], True: v[1]} for k, v in H.items()}
    print(build_all(H))
