# Genera las piezas SVG del perfil (editor, git log y proyectos) en claro y oscuro, con los colores de jorgemoreno.dev. Uso: python3 assets/generar.py
from xml.sax.saxutils import escape as x
import os
D=os.path.dirname(os.path.abspath(__file__))
T={'light':dict(bg='#f4f4f2',bar='#e9e9e5',fg='#14140f',mu='#8a8a80',line='#d9d9d3',k='#c81e1e',s='#0f766e',n='#b45309',p='#6d28d9'),
   'dark':dict(bg='#0f0f0c',bar='#1a1a16',fg='#ecece8',mu='#77776e',line='#2c2c26',k='#f87171',s='#5eead4',n='#fbbf24',p='#c4b5fd')}
R='#ef4444';M="'JetBrains Mono', 'Fira Code', SFMono-Regular, Consolas, 'DejaVu Sans Mono', monospace"
def row(a,b,parts,c,size=15):
    # parts: texto o (color, texto)
    s=''.join(f'<tspan fill="{c[p[0]]}">{x(p[1])}</tspan>' if isinstance(p,tuple) else x(p) for p in parts)
    return f'<text x="{a}" y="{b}" font-size="{size}" fill="{c["fg"]}" xml:space="preserve">{s}</text>'
def window(h,title,c,body):
    return (f'<rect x="1" y="1" width="898" height="{h-2}" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>'
            f'<path d="M1 13a12 12 0 0 1 12-12h874a12 12 0 0 1 12 12v27H1z" fill="{c["bar"]}"/>'
            f'<circle cx="24" cy="21" r="6" fill="{R}"/><circle cx="46" cy="21" r="6" fill="#fbbf24"/><circle cx="68" cy="21" r="6" fill="#34d399"/>'
            f'<rect x="96" y="9" width="{len(title)*9+34}" height="32" rx="6" fill="{c["bg"]}"/><rect x="96" y="9" width="{len(title)*9+34}" height="3" fill="{R}"/>'
            +row(113,30,[title],c,13)+body)
def save(name,h,title,body,alt):
    for m,c in T.items():
        open(f'{D}/{name}-{m}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}" role="img" aria-label="{x(alt)}" font-family="{M}">'
          '<style>.c{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}@media(prefers-reduced-motion:reduce){.c{animation:none}}</style>'
          +window(h,title,c,body(c))+'</svg>')
K=lambda t:('k',t);S=lambda t:('s',t);N=lambda t:('n',t);P=lambda t:('p',t);G=lambda t:('mu',t)
def hero(c):
    L=[[G('// jorgemoreno.dev')],
       [K('const '),P('jorge'),': ',N('Engineer'),' = {'],
       ['  name:      ',S("'Jorge Luis Moreno Lara'"),','],
       ['  role:      [',S("'Software Engineer'"),', ',S("'DevOps & Cloud'"),', ',S("'Full Stack'"),'],'],
       ['  certified: [',S("'IBM'"),', ',S("'Analysis and Software Development'"),'],'],
       ['  builds:    [',S("'enterprise platforms'"),', ',S("'ERP'"),', ',S("'automation'"),'],'],
       ['  connects:  [',S("'APIs'"),', ',S("'data'"),', ',S("'AI via MCP'"),'],'],
       ['  ships:     ',K('async'),' () => ',K('await '),P('deploy'),'({ tests: ',N('true'),', rollback: ',N('true'),' }),'],
       ['  motto:     ',S('"Software should solve real processes, not only look good."')],
       ['};']]
    out=''
    for i,l in enumerate(L):
        y=76+i*27; out+=row(24,y,[G(f'{i+1:>2}')],c,13)+row(62,y,l,c)
    y=76+len(L)*27
    out+=row(24,y,[G(f'{len(L)+1:>2}')],c,13)+row(62,y,[K('export default '),P('jorge'),';'],c)+f'<rect class="c" x="{62+22*9+2}" y="{y-14}" width="9" height="18" fill="{R}"/>'
    return out+f'<rect x="1" y="{y+22}" width="898" height="26" fill="{R}"/><text x="16" y="{y+39}" font-size="12" fill="#ffffff">⎇ main   ✓ 0 problems</text><text x="884" y="{y+39}" font-size="12" fill="#ffffff" text-anchor="end">TypeScript · UTF-8</text>'
save('editor',394,'jorge.ts',hero,'const jorge: Software Engineer, DevOps and Cloud, Full Stack, IBM certified. jorgemoreno.dev')
def log(c):
    out=row(24,76,[S('➜ '),P('~/career '),'git log --graph'],c)
    y=112
    for h,ref,fecha,rol,emp,desc in [('a1f9c3e','HEAD -> main','Jan 2025 - present','feat: Software Engineer, Backend and Data Systems','Discol SAS · Cartagena','Node.js, Express, TypeScript · internal platforms, data and reports'),
        ('7be04d2','internship','Sep 2024 - Mar 2025','feat: Full Stack Developer Intern','Discol SAS · Cartagena','Interfaces, APIs, integrations, authentication and validations'),
        ('3c5a810','origin','Jan 2024 - Sep 2024','init: Software Developer, Academic and Research','SENA · Cartagena','C#, ASP.NET, React, Node.js, MongoDB · access control and elections')]:
        out+=(f'<circle cx="34" cy="{y-5}" r="6" fill="{R}"/><rect x="33" y="{y+3}" width="2" height="62" fill="{c["line"]}"/>'
              +row(54,y,[N(h),' (',K(ref),') ',rol],c,14)+row(54,y+22,[G(f'{emp}  ·  {fecha}')],c,12.5)+row(54,y+43,[S('+ '),desc],c,12.5))
        y+=78
    return out
save('gitlog',340,'career.log',log,'Career: Software Engineer at Discol SAS since 2025; previously intern at Discol SAS and developer at SENA')
def proy(c):
    out=''
    for i,(f,col,desc,tec) in enumerate([('sigae.ts','#ef4444',['Administrative platform: accounting,','treasury, payroll and operations'],['Node','Express','React','SQL Server']),
        ('cashflow.pbix','#f59e0b',['Cash flow indicators and reports','for financial decisions'],['Power BI','SQL']),
        ('access.cs','#8b5cf6',['Registration and control of','access for people'],['C#','.NET','SQL']),
        ('fieldops.kt','#10b981',['Mobile app for field work','with data synchronization'],['Android','Kotlin'])]):
        a=20+(i%2)*434; b=58+(i//2)*138
        out+=(f'<rect x="{a}" y="{b}" width="426" height="128" rx="8" fill="none" stroke="{c["line"]}"/><rect x="{a}" y="{b+10}" width="3" height="108" fill="{col}"/>'
              +f'<circle cx="{a+22}" cy="{b+23}" r="5" fill="{col}"/>'+row(a+36,b+28,[f],c,15)
              +row(a+18,b+56,[G('/** '+desc[0])],c,12)+row(a+18,b+74,[G(' *  '+desc[1]+' */')],c,12)
              +row(a+18,b+108,[K('import '),'{ ',S(', '.join(tec)),' }'],c,12))
    return out
save('projects',346,'projects/',proy,'Projects: SIGAE, Cash Flow BI, Access Control, Field Ops App')
