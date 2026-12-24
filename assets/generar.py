# Genera el tablero del perfil (bloques) en claro y oscuro, con los colores de jorgemoreno.dev. Uso: python3 assets/generar.py
from xml.sax.saxutils import escape as x
import os
D=os.path.dirname(os.path.abspath(__file__))
T={'light':dict(bg='#ffffff',card='#f4f4f2',fg='#14140f',mu='#6f6f66',line='#e2e2dd',s='#0f766e',n='#b45309'),
   'dark':dict(bg='#0d1117',card='#15181d',fg='#f0f0ec',mu='#8d8d85',line='#2a2e35',s='#5eead4',n='#fbbf24')}
R='#ef4444';F="Inter, 'Segoe UI', Helvetica, Arial, sans-serif";M="'JetBrains Mono', SFMono-Regular, Consolas, 'DejaVu Sans Mono', monospace"
def t(a,b,s,z,f,w=400,extra=''): return f'<text x="{a}" y="{b}" font-size="{z}" font-weight="{w}" fill="{f}" xml:space="preserve" {extra}>{x(s)}</text>'
def box(a,b,w,h,c,fill=None): return f'<rect x="{a}" y="{b}" width="{w}" height="{h}" rx="18" fill="{fill or c["card"]}" stroke="{c["line"]}"/>'
def tag(a,b,s,c): return t(a,b,s,11,R,700,'letter-spacing="2.5"')
def body(c):
    o=''
    # nombre
    o+=box(0,0,590,250,c)+tag(32,44,'SOFTWARE ENGINEER · DEVOPS · FULL STACK',c)
    o+=t(30,112,'Jorge Luis',60,c['fg'],800,'letter-spacing="-2"')+t(30,174,'Moreno',60,R,800,'letter-spacing="-2"')
    o+=t(32,214,'I turn manual, spreadsheet-driven processes into',15,c['mu'])+t(32,234,'systems people can trust.',15,c['mu'])
    # cifras
    o+=box(602,0,298,250,c,R)
    for i,(n,l) in enumerate([('2+','years building software'),('8+','business solutions'),('30+','technologies')]):
        y=66+i*68; o+=t(628,y,n,40,'#ffffff',800)+t(724,y-9,l,13,'#ffffff',600)
    o+=f'<rect x="628" y="222" width="246" height="1" fill="#ffffff" opacity="0.4"/>'+t(628,240,'IBM Certified',11,'#ffffff',700,'letter-spacing="2"')
    # codigo
    o+=box(0,262,590,236,c,'#0f0f0c')
    K='#f87171';S='#5eead4';N='#fbbf24';G='#77776e';W='#ecece8'
    lines=[[(G,'// ship it, safely')],[(K,'async function '),(W,'release(change) {')],[(W,'  '),(K,'await '),(W,'test(change);')],[(W,'  '),(K,'await '),(W,'securityReview(change);')],
           [(W,'  '),(K,'const '),(W,'backup = '),(K,'await '),(W,'snapshot();')],[(W,'  '),(K,'return '),(W,'deploy(change, { rollback: backup });')],[(W,'}')]]
    for i,l in enumerate(lines):
        o+=f'<text x="28" y="{302+i*28}" font-size="15" font-family="{M}" xml:space="preserve">'+''.join(f'<tspan fill="{col}">{x(s)}</tspan>' for col,s in l)+'</text>'
    o+=f'<rect class="c" x="42" y="{302+6*28-14}" width="9" height="18" fill="{R}"/>'
    # ahora
    o+=box(602,262,298,236,c)+tag(626,298,'CAREER',c)
    for i,(a,b,d) in enumerate([('Software Engineer','Discol SAS','2025 - now'),('Full Stack Intern','Discol SAS','2024 - 2025'),('Developer, Research','SENA','2024')]):
        y=334+i*56; o+=f'<circle cx="632" cy="{y-5}" r="5" fill="{R if i==0 else c["mu"]}"/>'+(f'<rect x="631" y="{y+4}" width="2" height="40" fill="{c["line"]}"/>' if i<2 else '')+t(650,y,a,15,c['fg'],700)+t(650,y+20,f'{b} · {d}',12,c['mu'])
    # proyectos
    for i,(n,col,d,tec) in enumerate([('SIGAE','#ef4444',['Accounting, treasury,','payroll and operations'],'Node · React · SQL'),('Cash Flow BI','#f59e0b',['Cash flow indicators','and reports'],'Power BI · SQL'),
        ('Access Control','#8b5cf6',['Registration and','control of access'],'C# · .NET'),('Field Ops App','#10b981',['Field work with','data sync'],'Android · Kotlin')]):
        a=i*228; o+=box(a,510,216,150,c)+f'<rect x="{a+22}" y="532" width="28" height="4" rx="2" fill="{col}"/>'+t(a+22,566,n,17,c['fg'],800)+t(a+22,590,d[0],12,c['mu'])+t(a+22,607,d[1],12,c['mu'])+t(a+22,640,tec,11,col,700)
    # stack
    o+=box(0,672,900,96,c)+tag(32,704,'STACK',c)
    a=32
    for s in ['TypeScript','Node.js','React','Python','Odoo','C#','Kotlin','SQL','Docker','Linux','Nginx','CI/CD']:
        w=len(s)*7.6+22; o+=f'<rect x="{a}" y="720" width="{w:.0f}" height="28" rx="14" fill="{c["bg"]}" stroke="{c["line"]}"/>'+t(a+w/2,739,s,12,c['fg'],600,'text-anchor="middle"'); a+=int(w)+7
    return o
for m,c in T.items():
    open(f'{D}/board-{m}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="770" viewBox="-1 -1 902 770" role="img" aria-label="Jorge Luis Moreno Lara, Software Engineer: career, projects and stack" font-family="{F}">'
      '<style>.c{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}@media(prefers-reduced-motion:reduce){.c{animation:none}}</style>'+body(c)+'</svg>')
