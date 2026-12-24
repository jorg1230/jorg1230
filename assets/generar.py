# Genera las piezas SVG del perfil en claro y oscuro, con el estilo de jorgemoreno.dev. Uso: python3 assets/generar.py
from xml.sax.saxutils import escape as x
import os
D=os.path.dirname(os.path.abspath(__file__))
T={'light':dict(bg='#f4f4f2',fg='#14140f',mu='#55554e',card='#ffffff',line='#000000',lo='0.10',grid='0.05'),
   'dark':dict(bg='#0f0f0c',fg='#f4f4f2',mu='#a3a39b',card='#1a1a16',line='#ffffff',lo='0.14',grid='0.06')}
R='#ef4444';F="Inter, 'Segoe UI', Helvetica, Arial, sans-serif"
def t(a,b,s,size,fill,w=400,extra=''): return f'<text x="{a}" y="{b}" font-size="{size}" font-weight="{w}" fill="{fill}" {extra}>{x(s)}</text>'
def box(a,b,w,h,c,r=14): return f'<rect x="{a}" y="{b}" width="{w}" height="{h}" rx="{r}" fill="{c["card"]}" stroke="{c["line"]}" stroke-opacity="{c["lo"]}"/>'
def pill(a,b,s,c,anim): w=len(s)*8+42; return f'<g class="f" style="animation-delay:{anim}s">{box(a,b,w,32,c,16)}<circle cx="{a+18}" cy="{b+16}" r="4" fill="{R}"/>{t(a+30,b+21,s,13,c["fg"],600)}</g>'
def label(b,s,c): return f'<rect x="40" y="{b-4}" width="36" height="2" fill="{R}"/>'+t(88,b,s,12,R,700,'letter-spacing="3"')
def lines(a,b,ls,size,fill,lh=22): return ''.join(t(a,b+i*lh,l,size,fill) for i,l in enumerate(ls))
def save(name,h,body,alt):
    for m,c in T.items():
        svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}" role="img" aria-label="{x(alt)}" font-family="{F}">'
         f'<style>.f{{animation:f 5s ease-in-out infinite}}@keyframes f{{50%{{transform:translateY(-6px)}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
         f'<defs><pattern id="g" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M44 0H0V44" fill="none" stroke="{c["line"]}" stroke-opacity="{c["grid"]}"/></pattern></defs>'
         f'<rect width="900" height="{h}" rx="16" fill="{c["bg"]}"/><rect width="900" height="{h}" rx="16" fill="url(#g)"/>{body(c)}</svg>')
        open(f'{D}/{name}-{m}.svg','w').write(svg)
big=lambda a,b,s,fill,size=96,extra='': t(a,b,s,size,fill,800,'letter-spacing="-3" '+extra)
save('hero',420,lambda c:
    t(40,44,'JORGE LUIS MORENO',11,c['mu'],500,'letter-spacing="3"')+t(860,44,'PORTFOLIO — ©2026',11,c['mu'],500,'letter-spacing="3" text-anchor="end"')
    +big(40,140,'JORGE',c['fg'])+big(40,232,'LUIS',c['fg'])+big(860,330,'MORENO',R,112,'text-anchor="end"')
    +pill(470,80,'Full Stack',c,0)+pill(640,128,'DevOps',c,1)+pill(520,182,'Data',c,2)+pill(690,214,'APIs',c,3)+pill(300,196,'Mobile',c,1.5)
    +lines(40,290,['Software Engineer · DevOps','and Cloud Specialist','IBM Certified · Analysis and','Software Development Technologist'],15,c['mu'])
    +f'<rect x="40" y="378" width="820" height="2" fill="{R}"/>'+t(450,406,'jorgemoreno.dev',13,c['fg'],700,'letter-spacing="3" text-anchor="middle"'),
    'Jorge Luis Moreno Lara, Software Engineer, DevOps and Cloud Specialist, IBM Certified')
save('about',350,lambda c:
    label(48,'ABOUT ME',c)+''.join(t(40,96+i*34,s,28,c['fg'],800,'letter-spacing="-1"') for i,s in enumerate(['Building enterprise','software for','operations, data and','business processes']))
    +lines(490,92,['My experience combines backend services, APIs,','administrative interfaces, desktop applications,','Android solutions, relational databases, file','processing, dashboards and reporting.'],15,c['mu'],24)
    +''.join(t(40+i*140,252,n,34,R,800)+t(40+i*140,270,l,10,c['mu'],600,'letter-spacing="1"') for i,(n,l) in enumerate([('2+','YEARS'),('8+','BUSINESS SOLUTIONS'),('30+','TECHNOLOGIES')]))
    +f'<rect x="490" y="226" width="3" height="62" fill="{R}"/>'+lines(508,246,['"Software should solve real processes,','not only look good."'],17,c['fg'],24)+t(508,288,'— Jorge Luis Moreno Lara',11,c['mu'],600,'letter-spacing="1"'),
    'About me: building enterprise software for operations, data and business processes')
def exp(c):
    out=label(48,'WORK EXPERIENCE',c)+t(40,86,'A track record building systems.',26,c['fg'],800,'letter-spacing="-1"')
    for i,(n,fecha,rol,emp,ls) in enumerate([('01','Jan 2025 - Present',['Software Engineer','Backend and Data Systems'],'Discol SAS · Cartagena',['Internal solutions for administrative','processes, operational data and reports.','APIs with Node.js, Express and TypeScript.']),
        ('02','Sep 2024 - Mar 2025',['Full Stack','Developer Intern'],'Discol SAS · Cartagena',['Interfaces, backend services, data','integrations and internal tools.','Authentication, validations and reports.']),
        ('03','Jan 2024 - Sep 2024',['Software Developer','Academic and Research'],'SENA · Cartagena',['Academic and institutional solutions with','C#, ASP.NET, React, Node.js and MongoDB.','Access control and election processes.'])]):
        a=40+i*277; out+=box(a,108,265,218,c)+t(a+18,136,n,16,R,800)+t(a+247,135,fecha,10,c['mu'],500,'text-anchor="end"')+t(a+18,170,rol[0],17,c['fg'],800)+t(a+18,192,rol[1],17,c['fg'],800)+t(a+18,214,emp,11,c['mu'])+lines(a+18,246,ls,11.5,c['mu'],20)
    return out
save('experience',350,exp,'Work experience: Discol SAS and SENA, Cartagena')
def proy(c):
    out=label(48,'PROJECTS',c)+t(40,82,'Enterprise systems connected to real data, processes and operations.',15,c['mu'])
    for i,(k,n,col,ls,tec) in enumerate([('SI','SIGAE','#dc2626',['Administrative platform: accounting,','treasury, payroll and operations with','dashboards, reports and cash flow.'],'Node.js · Express · TypeScript · React · SQL Server'),
        ('CA','Cash Flow BI','#ea7a1c',['Cash flow indicators and reports','for financial decisions.'],'Power BI · SQL'),
        ('AC','Access Control','#7c4ddb',['Registration and control of','access for people.'],'C# · .NET · SQL'),
        ('FI','Field Ops App','#0f9d76',['Mobile app for work in the field,','with data synchronization.'],'Android · Kotlin')]):
        a=40+(i%2)*416; b=104+(i//2)*196
        out+=(f'<rect x="{a}" y="{b}" width="404" height="184" rx="14" fill="{col}"/><rect x="{a}" y="{b}" width="404" height="184" rx="14" fill="url(#g)"/>'
              +t(a+384,b+84,k,76,'#ffffff',800,'text-anchor="end" opacity="0.28"')+t(a+22,b+50,n,24,'#ffffff',800)+lines(a+22,b+86,ls,13,'#ffffff',20)+t(a+22,b+164,tec,11,'#ffffff',600,'opacity="0.85"'))
    return out
save('projects',500,proy,'Projects: SIGAE, Cash Flow BI, Access Control, Field Ops App')
