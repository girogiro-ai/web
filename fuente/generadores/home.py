from gen import *

HOME_CSS = r'''
.heroGrid{display:grid;grid-template-columns:980px minmax(0,1fr);align-items:center;gap:0}.heroAg{display:flex;justify-content:center;font-size:300px}
.bounce{transform-origin:50% 100%;animation:bounce 4.8s ease-in-out 1s infinite}@keyframes bounce{0%,62%,100%{transform:translateY(0) scale(1,1)}66%{transform:translateY(0) scale(1.06,0.92)}72%{transform:translateY(-22%) scale(0.97,1.04)}78%{transform:translateY(0) scale(1.05,0.94)}82%{transform:translateY(0) scale(1,1)}85%{transform:translateY(0) scale(1.03,0.96)}89%{transform:translateY(-9%) scale(0.99,1.01)}93%{transform:translateY(0) scale(1.02,0.98)}96%{transform:translateY(0) scale(1,1)}}.bounce .eyes{animation:lookSide 7s ease-in-out infinite}@keyframes lookSide{0%,8%{transform:translate(0,0)}14%,46%{transform:translate(-30%,0)}52%,60%{transform:translate(0,0)}66%,92%{transform:translate(30%,0)}100%{transform:translate(0,0)}}
.quiz{display:grid;grid-template-columns:5fr 7fr;grid-template-areas:"head opts" "res opts";gap:32px 64px;counter-reset:n;align-items:start}.qhead{grid-area:head}.qopts{grid-area:opts;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.qres{grid-area:res;padding:28px}
.opt{display:flex;gap:14px;align-items:flex-start;padding:20px;cursor:pointer;font-size:16px;line-height:1.45;min-height:100%;box-sizing:border-box;transition:transform .15s}.opt:hover{transform:translateY(-2px)}.opt input{position:absolute;opacity:0;width:1px;height:1px}.opt input:checked{counter-increment:n}
.ck{flex-shrink:0;width:24px;height:24px;border-radius:50%;border:1.5px solid #9FA9AE;display:flex;align-items:center;justify-content:center;background:rgba(255,255,255,0.7)}.ck svg{opacity:0}
.opt:has(input:checked){background:linear-gradient(135deg,rgba(145,191,228,0.45),rgba(145,191,228,0.2))}.opt:has(input:checked) .ck{background:#15161A;border-color:#15161A}.opt:has(input:checked) .ck svg{opacity:1}.opt:has(input:focus-visible){outline:2px solid #15161A;outline-offset:2px}
.qcount::before{content:counter(n)}.qon,.rb{display:none}.quiz:has(input:checked) .qon{display:block}.quiz:has(input:checked) .qoff{display:none}
.quiz:has(#q1:checked) .rb-aios,.quiz:has(#q2:checked) .rb-ven,.quiz:has(#q4:checked) .rb-ven,.quiz:has(#q3:checked) .rb-ops,.quiz:has(#q5:checked) .rb-dat,.quiz:has(#q6:checked) .rb-for{display:flex}
.rb{align-items:center;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid rgba(203,204,208,0.6);text-decoration:none;font-family:Outfit,sans-serif;font-size:18px}
.qag{font-size:96px;display:flex;margin-top:28px;transition:transform .3s}.quiz:has(input:checked) .qag{transform:translateY(-6px)}.quiz:has(input:checked) .qag .eye{height:0.05em;border-radius:0 0 0.1em 0.1em;animation:none}
.why>div{padding-top:24px;border-top:1px solid #CBCCD0}.why h3{font-size:26px}.why p{margin-top:12px}
.track{--pad:80px;--ah:45px;position:relative;height:150px;overflow:hidden;margin:24px calc(-1 * var(--pad)) 0}.walk{position:absolute;bottom:20px;left:calc(-2 * var(--ah));animation:walk 10s linear infinite}.hop{animation:hop 10s ease-in-out infinite}
@keyframes walk{0%{left:calc(-2 * var(--ah))}16%,24%{left:calc(var(--pad) + (100% - 2 * var(--pad)) * 0.1667 - var(--ah))}40%,48%{left:calc(50% - var(--ah))}64%,72%{left:calc(100% - var(--pad) - (100% - 2 * var(--pad)) * 0.1667 - var(--ah))}88%,100%{left:100%}}
@keyframes hop{0%,17%,23%,41%,47%,65%,71%,100%{transform:translateY(0)}20%,44%,68%{transform:translateY(-30px)}}
.pathBox{position:relative;width:1280px;height:680px;margin-top:48px}.stop{position:absolute;border-radius:50%}
.pnum{font-family:Outfit,sans-serif;font-size:15px;color:#33353D}.ptx{position:absolute}.ptx h3{font-size:28px;margin-top:6px}.ptx p{margin-top:10px}
.pAg{position:absolute;left:0;top:0;offset-rotate:0deg;offset-anchor:center;z-index:5}.pHop{animation:hop2 15s ease-in-out infinite}
.pD{offset-path:path('M -100 240 H 480 Q 586 240 586 170 A 114 114 0 0 1 814 170 V 360 A 114 114 0 0 0 928 474 H 1380');animation:alongD 15s ease-in-out infinite}
@keyframes jumpD{0%,16%,24%,40%,48%,64%,72%,100%{transform:translate(0,0)}18.5%,21.5%{transform:translate(0,-100px)}42.5%,45.5%{transform:translate(0,114px)}66.5%,69.5%{transform:translate(81px,-81px)}}
@keyframes alongD{0%{offset-distance:0%}16%,24%{offset-distance:17.86%}40%,48%{offset-distance:47.45%}64%,72%{offset-distance:71.55%}92%,100%{offset-distance:100%}}
.pM{offset-path:path('M 70 -40 V 160 C 70 290 280 250 280 370 V 520 C 280 650 70 610 70 730 V 960');animation:alongM 15s ease-in-out infinite}
@keyframes alongM{0%{offset-distance:0%}16%,24%{offset-distance:10.66%}40%,48%{offset-distance:48.36%}64%,72%{offset-distance:86.88%}92%,100%{offset-distance:100%}}
@keyframes hop2{0%,17%,23%,41%,47%,65%,71%,100%{transform:translateY(0)}20%,44%,68%{transform:translateY(-20px)}}
.s1{animation:lit1 15s infinite}.s2{animation:lit2 15s infinite}.s3{animation:lit3 15s infinite}
@keyframes lit1{0%,15%,25%,100%{background:rgba(255,255,255,0.5)}17%,23%{background:rgba(145,191,228,0.45)}}
@keyframes lit2{0%,39%,49%,100%{background:rgba(255,255,255,0.5)}41%,47%{background:rgba(145,191,228,0.45)}}
@keyframes lit3{0%,63%,73%,100%{background:rgba(255,255,255,0.5)}65%,71%{background:rgba(145,191,228,0.45)}}
.more summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;gap:8px;min-height:44px;font-weight:500;font-size:15px}.more summary::-webkit-details-marker{display:none}.more summary::after{content:'';width:8px;height:8px;border-right:1.5px solid #15161A;border-bottom:1.5px solid #15161A;transform:rotate(45deg) translateY(-3px)}.more[open] summary::after{transform:rotate(-135deg)}.more .c,.more[open] .o{display:none}.more[open] .c{display:inline}
.marq{--pad:80px;overflow:hidden;margin:36px calc(-1 * var(--pad)) 0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}.mtrack{display:flex;gap:56px;width:max-content;animation:marq 45s linear infinite}.mtrack span{font-family:Outfit,sans-serif;font-size:34px;line-height:1.3;white-space:nowrap;color:#15161A}.mtrack .b{font-weight:600}.mtrack .r{font-weight:400;color:#33353D}@keyframes marq{to{transform:translateX(-50%)}}
.qhd{margin-right:-80px;padding-right:80px;overflow-x:clip}@container (max-width:600px){.qhd{margin-right:-20px;padding-right:20px}}.roll{flex-shrink:0;animation:rollIn 2.2s cubic-bezier(.25,.7,.25,1) .3s both}@keyframes rollIn{0%{transform:translateX(560px) rotate(730deg)}100%{transform:translateX(0) rotate(0)}}
.qgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px 40px;margin-top:48px}.qgrid>div{display:flex;gap:16px;align-items:flex-start}.qgrid p{font-family:Outfit,sans-serif;font-size:21px;line-height:1.35;color:#15161A;margin:6px 0 0}.qi{flex-shrink:0;margin-top:4px}.qhd{display:flex;align-items:center;justify-content:space-between;gap:24px}.qgrid .b,.qgrid .r{font-weight:400;color:#15161A}
.hl{color:#2F6EA3}.ico{width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;margin-bottom:4px}
.photo{width:100%;aspect-ratio:1/1;border-radius:8px;background:#E6E8EE;display:flex;align-items:center;justify-content:center;font-size:13px;color:#33353D}
.aiCard{display:grid;grid-template-columns:5fr 7fr;gap:56px;padding:48px;text-decoration:none}
@container (max-width:600px){.qgrid{grid-template-columns:minmax(0,1fr);gap:20px;margin-top:28px}.qgrid p{font-size:18px;margin-top:4px}.qhd .ag{font-size:64px !important}.marq{--pad:20px;margin-top:24px}.mtrack{gap:36px}.mtrack span{font-size:22px}.quiz{grid-template-columns:minmax(0,1fr);grid-template-areas:"head" "opts" "res";gap:24px}.qopts{grid-template-columns:minmax(0,1fr);gap:10px}.qres{padding:22px}.opt{padding:16px;font-size:15px}.qag{font-size:64px;margin-top:16px}.track{--pad:20px;--ah:32px}.heroGrid{grid-template-columns:minmax(0,1fr);gap:8px}.heroAg{order:-1;font-size:130px;justify-content:flex-start;padding:8px 0 16px}.quote{font-size:24px;margin-top:24px}.list li{font-size:16px;padding:16px 0 16px 26px}.list li::before{top:24px}.why h3{font-size:21px}.track{height:120px}.pathBox{width:350px;height:960px;margin-top:32px}.ptx h3{font-size:21px}.aiCard{grid-template-columns:minmax(0,1fr);gap:20px;padding:28px 24px}.gs2{grid-template-columns:minmax(0,1fr) !important;gap:32px !important}}
'''

SITU = ['Haces cotizaciones, propuestas o presentaciones desde cero cada vez.', 'Copias datos a mano de un sistema a otro.',
        'El seguimiento a clientes y prospectos depende de la memoria de cada persona.', 'Te cuesta ver qué está pasando en operación, ventas o cuentas.',
        'Compraste una herramienta que el equipo no termina de usar.']

WHY = [('Soluciones <span class="hl">a medida</span>', 'Partimos del problema concreto de tu operación y construimos lo que necesita tu empresa, sin complicaciones.'),
       ('Doble mirada <span class="hl">técnica y de negocio</span>', 'Sabemos cómo funciona la IA por dentro y conocemos cómo se opera una empresa en el día a día.'),
       ('Acompañamiento <span class="hl">mano a mano</span>', 'Trabajamos junto a tu equipo hasta que la solución se usa de verdad, se entiende y genera impacto.')]

PHASES = [('01', 'Discovery', 'Leemos tu operación y detectamos dónde la IA resuelve un problema real con mayor impacto.'),
          ('02', 'Diseño e implementación', 'Diseñamos y construimos a la vez: definimos flujos y reglas, conectamos con tus sistemas, probamos sobre casos reales y ajustamos contigo hasta dejarla funcionando.'),
          ('03', 'Adopción', 'Acompañamos al equipo en el uso cotidiano para que la solución se integre de verdad en la operación.')]

ICONS = {
    'aios': '<path d="M9 4.5a3 3 0 0 0-3 3 3 3 0 0 0-2 4.5 3 3 0 0 0 2 4.5 3 3 0 0 0 3 3 3 3 0 0 0 3-3V7.5a3 3 0 0 0-3-3z"></path><path d="M15 4.5a3 3 0 0 1 3 3 3 3 0 0 1 2 4.5 3 3 0 0 1-2 4.5 3 3 0 0 1-3 3 3 3 0 0 1-3-3"></path><path d="M9 9.5h1.5M13.5 13h1.5M9 14.5h1"></path>',
    'ops': '<circle cx="12" cy="12" r="3"></circle><circle cx="12" cy="12" r="7"></circle><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M16.9 16.9l2.1 2.1M4.9 19.1l2.1-2.1M16.9 7.1l2.1-2.1"></path>',
    'ven': '<path d="M3 4h18l-7 8.5V18l-4 2v-7.5z"></path>',
    'dat': '<path d="M3 20h18M5 20v-8M10.5 20V5M16 20v-11"></path>',
    'for': '<path d="M2 9l10-5 10 5-10 5z"></path><path d="M6 11v5c3 2 9 2 12 0v-5M22 9v5"></path>'}

def icon(k):
    return '<span class="glass ico"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#15161A" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">%s</svg></span>' % ICONS[k]

CARDS = [('ops', 'Operaciones y procesos', 'Procesos ordenados y tareas repetitivas automatizadas, para que la operación no dependa de la memoria de cada persona.'),
         ('ven', 'Ventas, comercial y clientes', 'Seguimiento con contexto, propuestas sin empezar de cero y un CRM ordenado para no perder oportunidades ni clientes.'),
         ('dat', 'Datos, visibilidad y control', 'Tableros y alertas para saber qué está pasando en tu negocio sin armar reportes a mano.'),
         ('for', 'Formación y adopción', 'Formación práctica y acompañamiento para que tu equipo use la IA en su trabajo de cada día.')]

TEAM = [('Claudia', 'Claudia Robledo', 'Co-founder · Operaciones, clientes y herramientas internas de IA', 'https://www.linkedin.com/in/claudiarobledo/',
         ['Operación de clientes de punta a punta: implementación, customer success, retención y expansión de cuentas corporativas.',
          'Herramientas internas con IA conectadas a los datos de la empresa: un brain centralizado de interacciones, alertas tempranas de churn y evaluadores automáticos de calidad de reuniones.',
          'Organización de equipos de operación: estructura, planificación de capacidad, contratación y desarrollo.',
          'Control financiero, riesgos y cumplimiento en banca y seguros.']),
        ('Florencia', 'Florencia Gorrini', 'Co-founder · Ingresos, crecimiento e IA a escala', 'https://www.linkedin.com/in/florenciagorrini/',
         ['Estrategia de ingresos y Revenue Operations a nivel global: procesos de captación, ventas y expansión en una startup SaaS que escaló de 4 a 8 millones de dólares en ingresos hasta su adquisición.',
          'Implementación de IA de punta a punta en procesos de alto volumen, como los equipos de selección de grandes empresas con más de 1.000 contrataciones al mes.',
          'Desarrollo de producto desde cero como parte del founding team, como líder de revenue y chief of staff.',
          'Integración de equipos, sistemas y procesos en una fusión o adquisición.',
          'Calidad y disponibilidad de los datos comerciales para que la dirección decida con información fiable.'])]

def phase_text(n, t, d, style):
    return '<div class="ptx" style="%s"><div class="pnum">%s</div><h3>%s</h3><p class="tx">%s</p></div>' % (style, n, t, d)

def method_desktop():
    c = ['<div class="pathBox dsk">',
         '<svg aria-hidden="true" width="1280" height="680" viewBox="0 0 1280 680" style="position: absolute; inset: 0; overflow: visible"><path d="M -100 240 H 480 Q 586 240 586 170 A 114 114 0 0 1 814 170 V 360 A 114 114 0 0 0 928 474 H 1380" fill="none" stroke="#9FA9AE" stroke-width="2"></path></svg>',
         '<div class="glass stop s1" style="left: 184px; top: 184px; width: 112px; height: 112px"></div>',
         '<div class="glass stop s2" style="left: 644px; top: 0px; width: 112px; height: 112px"></div>',
         '<div class="glass stop s3" style="left: 791px; top: 385px; width: 112px; height: 112px"></div>',
         phase_text(*PHASES[0], 'left: 140px; top: 330px; width: 300px'),
         phase_text(*PHASES[1], 'left: 862px; top: 20px; width: 380px'),
         phase_text(*PHASES[2], 'left: 862px; top: 516px; width: 380px'),
         '<div class="pAg pD"><div class="pHop">' + AGENT(64) + '</div></div>',
         '</div>']
    return '\n'.join(c)

def method_mobile():
    c = ['<div class="pathBox mob">',
         '<svg aria-hidden="true" width="350" height="960" viewBox="0 0 350 960" style="position: absolute; inset: 0; overflow: visible"><path d="M 70 -40 V 160 C 70 290 280 250 280 370 V 520 C 280 650 70 610 70 730 V 960" fill="none" stroke="#9FA9AE" stroke-width="2"></path></svg>',
         '<div class="glass stop s1" style="left: 20px; top: 40px; width: 100px; height: 100px"></div>',
         '<div class="glass stop s2" style="left: 230px; top: 390px; width: 100px; height: 100px"></div>',
         '<div class="glass stop s3" style="left: 20px; top: 750px; width: 100px; height: 100px"></div>',
         phase_text(*PHASES[0], 'left: 140px; top: 30px; width: 210px'),
         phase_text(*PHASES[1], 'left: 0; top: 340px; width: 210px'),
         phase_text(*PHASES[2], 'left: 140px; top: 740px; width: 210px'),
         '<div class="pAg pM"><div class="pHop">' + AGENT(44) + '</div></div>',
         '</div>']
    return '\n'.join(c)

def body(m):
    L = links(m)
    o = [header(m, L, '')]
    # 1 cabecera con agente
    o.append('<section class="wrap" style="view-timeline-name: --hero; padding-top: %s; padding-bottom: %s">' % (('48px', '64px') if m else ('96px', '120px')))
    o.append('<div class="heroGrid"><div>')
    o.append('<h1 class="h1">Diseñamos e implementamos sistemas de Inteligencia Artificial para tu empresa.</h1>')
    o.append('<p class="sub" style="max-width: 680px; margin-top: 28px; font-size: %s">Detectamos dónde la IA aporta más en tu empresa, diseñamos la solución a medida, la ponemos en marcha y acompañamos a tu equipo hasta que la usa de verdad.</p>' % ('17px' if m else '20px'))
    o.append('<div style="display: flex; flex-wrap: wrap; gap: 12px; margin-top: 36px"><a class="btn" href="%s">Hablemos</a></div>' % L['hab'])
    o.append('</div><div class="heroAg"><div class="bounce">' + AGENT(300 if not m else 130).replace('style="font-size: %dpx"' % (300 if not m else 130), 'style="font-size: 1em"') + '</div></div></div></section>')
    # 2 te suena: letrero en movimiento
    QUOTES = ['Quiero usar la IA, pero no sé por dónde empezar.', 'Hago cotizaciones desde cero cada vez.', 'Copio datos a mano de un sistema a otro.',
              'El seguimiento de clientes depende de mi memoria.', 'No veo qué está pasando en ventas ni en operación.', 'Compramos una herramienta que nadie usa.']
    items = ''.join('<span class="%s">“%s”</span>' % ('b' if i % 2 == 0 else 'r', q) for i, q in enumerate(QUOTES))
    QI = ['<circle cx="12" cy="12" r="9"></circle><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17.5h.01"></path>',
          '<path d="M7 3h7l4 4v14H7z"></path><path d="M14 3v4h4M10 12h5M10 16h5"></path>',
          '<rect x="8" y="8" width="12" height="12" rx="2"></rect><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"></path>',
          '<path d="M5 4h14v12l-4 4H5z"></path><path d="M15 20v-4h4M9 9h6M9 12h4"></path>',
          '<path d="M3 3l18 18M10.6 6.1A9.8 9.8 0 0 1 12 6c5 0 9 6 9 6a16 16 0 0 1-2.6 3.3M6.6 6.6C4.2 8.2 3 12 3 12s4 6 9 6a8.6 8.6 0 0 0 4.2-1.1"></path>',
          '<path d="M3 8l9-5 9 5v8l-9 5-9-5z"></path><path d="M3 8l9 5 9-5M12 13v8"></path>']
    def qicon(i):
        return '<svg class="qi" aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#9BBEE0" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % QI[i]
    o.append('<section class="wrap sec line"><div class="qhd"><h2 class="h2">¿Te suena alguna de estas situaciones?</h2><div class="roll">' + AGENT(88) + '</div></div>')
    o.append('<div class="qgrid">' + ''.join('<div>%s<p class="%s">“%s”</p></div>' % (qicon(i), 'b' if i % 2 == 0 else 'r', q) for i, q in enumerate(QUOTES)) + '</div>')
    o.append('<div class="glass" style="display: flex; flex-wrap: wrap; align-items: center; justify-content: center; text-align: center; gap: 16px 24px; width: fit-content; max-width: 100%%; box-sizing: border-box; margin: 48px auto 0; padding: 24px 32px; background: rgba(255,255,255,0.85)"><p class="sub" style="margin: 0">Si alguna te suena, podemos ayudarte.</p><a class="btn" href="%s">Hablemos</a></div></section>' % L['hab'])
    # 3 por qué giro
    o.append('<section class="wrap sec line"><h2 class="h2">¿Por qué giro?</h2>')
    o.append('<div class="g3 why" style="margin-top: 48px">' + ''.join('<div><h3>%s</h3><p class="tx">%s</p></div>' % w for w in WHY) + '</div>')
    o.append('<div class="track"><div class="walk"><div class="hop">' + AGENT(90 if not m else 64) + '</div></div></div></section>')
    # servicios
    o.append('<section id="servicios" class="wrap sec line"><h2 class="h2">En qué te podemos ayudar</h2>')
    o.append('<a class="glass aiCard" href="%s" style="margin-top: 40px"><div>'
             '%s<h3 style="font-size: 44px; margin-top: 16px">AI OS</h3><p style="font-family: Outfit, sans-serif; font-size: 21px; margin-top: 6px; color: #33353D">AI Operating System. El cerebro de tu empresa.</p>'
             '<p class="tx" style="margin-top: 16px">Toda la información de tu empresa en un solo sitio, siempre actualizada, y agentes de IA que trabajan con ella.</p><p style="font-weight: 600; font-size: 15px; margin-top: 24px">Ver más →</p></div>'
             '<div class="g3" style="gap: 0; align-self: center">' % (L['aios'], icon('aios')) +
             ''.join('<div style="padding: 8px 20px; border-left: 1px solid #CBCCD0"><div style="font-size: 17px; font-weight: 600; margin-bottom: 8px">%s</div><div style="font-size: 14px; line-height: 1.5; color: #33353D">%s</div></div>' % x for x in
                     [('Crear tu AI OS', 'Todo lo que sabe tu empresa, reunido y ordenado.'), ('Mantenerlo vivo', 'Agentes que lo actualizan, con revisión humana.'), ('Usarlo cada día', 'Asistentes y tareas con la información real.')]) +
             '</div></a>')
    o.append('<div class="g4" style="margin-top: 20px">' + ''.join(
        '<a class="glass" href="%s" style="padding: 28px; text-decoration: none; display: flex; flex-direction: column; gap: 12px">%s<h3 style="font-size: 23px">%s</h3><p class="tx" style="font-size: 15px; flex-grow: 1">%s</p><span style="font-weight: 600; font-size: 15px">Ver más →</span></a>' % (L[k], icon(k), t, d) for k, t, d in CARDS) + '</div>')
    o.append('<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px 32px; margin-top: 48px"><p class="sub" style="margin: 0">¿Tu reto cruza varias áreas o no encaja en ningún bloque? Cuéntanoslo y lo bajamos a tierra contigo.</p><a class="btn2" href="%s">Hablemos</a></div></section>' % L['hab'])
    # 4 método
    o.append('<section id="metodo" class="wrap sec line"><h2 class="h2">Cómo trabajamos</h2><p class="sub">Un ciclo de mejora continua con tu empresa en el centro. Al terminar, vuelve a empezar con el siguiente problema de más impacto.</p>')
    o.append(method_mobile() if m else method_desktop())
    o.append('</section>')
    # 5 equipo
    o.append('<section id="equipo" class="wrap sec line"><h2 class="h2">Quiénes somos</h2><div class="g2" style="margin-top: 40px">')
    for short, name, role, li, pts in TEAM:
        o.append('<div class="glass" style="padding: %s; display: flex; flex-direction: column; gap: 18px">' % ('20px' if m else '28px') +
                 (('<img class="photo" src="%s" alt="%s" style="object-fit: cover; display: block">' % (PHOTOS[short][0], name)) if short in PHOTOS else ('<div data-picture-slot class="photo">Foto de %s</div>' % short)) +
                 '<div><h3 style="font-size: %s">%s</h3><p style="margin-top: 4px; font-size: 15px; color: #33353D">%s</p></div>' % ('24px' if m else '30px', name, role) +
                 (('<a href="%s" style="font-weight: 600; font-size: 15px">LinkedIn ↗</a><details class="more"><summary><span class="o">Conocer más</span><span class="c">Ver menos</span></summary>' % li) if m else '') +
                 '<ul style="padding-left: 20px; font-size: %s; line-height: 1.6; color: #33353D; display: flex; flex-direction: column; gap: 8px; margin-top: %s">' % ('14px' if m else '15px', '14px' if m else '0') +
                 ''.join('<li>%s</li>' % p for p in pts) + '</ul>' +
                 ('</details></div>' if m else '<a href="%s" style="font-weight: 600; font-size: 15px; margin-top: auto">LinkedIn ↗</a></div>' % li))
    o.append('</div></section>')
    o.append(cta(L))
    o.append(footer())
    return '\n'.join(o)

if __name__ == '__main__':
    import sys
    hd, hm = int(sys.argv[1]), int(sys.argv[2])
    W('Main.dc.html', page('Giro · Inicio (ordenador)', 1440, hd, body(False), HOME_CSS + CTA_CSS))
    W('Inicio-movil.dc.html', page('Giro · Inicio (móvil)', 390, hm, body(True), HOME_CSS + CTA_CSS))
    print('ok')
