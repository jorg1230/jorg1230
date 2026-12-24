# Genera las secciones del perfil en claro y oscuro (colores de jorgemoreno.dev). Uso: python3 assets/generar.py
from xml.sax.saxutils import escape as x
import os
D=os.path.dirname(os.path.abspath(__file__))
T={'light':dict(bg='#ffffff',card='#f6f6f4',fg='#14140f',mu='#63635b',line='#e2e2dd',chip='#ffffff'),
   'dark':dict(bg='#0d1117',card='#141820',fg='#f0f0ec',mu='#9a9a92',line='#2a3039',chip='#1c212b')}
R='#ef4444';F="Inter, 'Segoe UI', Helvetica, Arial, sans-serif";M="'JetBrains Mono', SFMono-Regular, Consolas, 'DejaVu Sans Mono', monospace"
def t(a,b,s,z,f,w=400,extra=''): return f'<text x="{a}" y="{b}" font-size="{z}" font-weight="{w}" fill="{f}" xml:space="preserve" {extra}>{x(s)}</text>'
def box(a,b,w,h,c,fill=None,stroke=None): return f'<rect x="{a}" y="{b}" width="{w}" height="{h}" rx="16" fill="{fill or c["card"]}" stroke="{stroke or c["line"]}"/>'
def titulo(n,s,c): return (f'<rect x="0" y="6" width="44" height="30" rx="8" fill="{R}"/>'+t(22,26,n,13,'#ffffff',800,f'text-anchor="middle" font-family="{M}"')
    +t(58,29,s,24,c['fg'],800,'letter-spacing="-0.5"')+f'<rect x="{70+len(s)*13}" y="21" width="{max(0,828-len(s)*13)}" height="1" fill="{c["line"]}"/>')
def chips(a,b,maxw,items,c):
    o='';px,py=a,b
    for n,col in items:
        w=int(len(n)*7.2)+34
        if px+w>a+maxw: px,py=a,py+34
        o+=f'<rect x="{px}" y="{py}" width="{w}" height="27" rx="8" fill="{c["chip"]}" stroke="{c["line"]}"/><circle cx="{px+13}" cy="{py+13.5}" r="4" fill="{col}"/>'+t(px+23,py+18,n,12,c['fg'],600)
        px+=w+7
    return o
def save(name,h,body,alt):
    for m,c in T.items():
        open(f'{D}/{name}-{m}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="-1 -1 902 {h+2}" role="img" aria-label="{x(alt)}" font-family="{F}">'
          '<style>.c{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}.f{animation:f 5s ease-in-out infinite}@keyframes f{50%{transform:translateY(-5px)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>'+body(c)+'</svg>')
def hero(c):
    o=(f'<defs><pattern id="g" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M34 0H0V34" fill="none" stroke="{c["fg"]}" stroke-opacity="0.06"/></pattern>'
       f'<radialGradient id="r" cx="0.85" cy="0.2" r="0.7"><stop offset="0" stop-color="{R}" stop-opacity="0.28"/><stop offset="1" stop-color="{R}" stop-opacity="0"/></radialGradient></defs>')
    o+=box(0,0,900,320,c)+'<rect width="900" height="320" rx="16" fill="url(#g)"/><rect width="900" height="320" rx="16" fill="url(#r)"/>'
    o+=t(40,52,'~/jorg1230 $ whoami',14,R,600,f'font-family="{M}"')+f'<rect class="c" x="212" y="39" width="9" height="17" fill="{R}"/>'
    o+=t(38,124,'Jorge Luis',62,c['fg'],800,'letter-spacing="-2"')+t(38,190,'Moreno Lara',62,R,800,'letter-spacing="-2"')
    o+=t(40,232,'Software Engineer  |  DevOps and Cloud Specialist  |  IBM Certified',16,c['fg'],700)+t(40,258,'Analysis and Software Development Technologist',15,c['mu'])
    o+=chips(40,276,500,[('Backend','#22c55e'),('Data','#38bdf8'),('Automation','#f59e0b'),('Cloud','#a78bfa')],c)
    o+=box(560,44,300,214,c,'#0f0f0c','#2c2c26')+''.join(f'<circle cx="{582+i*20}" cy="66" r="5" fill="{col}"/>' for i,col in enumerate([R,'#fbbf24','#34d399']))
    K='#f87171';S='#5eead4';N='#fbbf24';W='#ecece8'
    for i,l in enumerate([[(K,'const '),(W,'engineer = {')],[(W,'  focus: '),(S,"'enterprise'"),(W,',')],[(W,'  years: '),(N,'2'),(W,',')],[(W,'  solutions: '),(N,'8'),(W,',')],[(W,'  stack: '),(N,'30'),(W,',')],[(W,'  openTo: '),(S,"'work'")],[(W,'};')]]):
        o+=f'<text x="580" y="{98+i*23}" font-size="14" font-family="{M}" xml:space="preserve">'+''.join(f'<tspan fill="{col}">{x(s)}</tspan>' for col,s in l)+'</text>'
    return o
save('hero',320,hero,'Jorge Luis Moreno Lara, Software Engineer, DevOps and Cloud Specialist, IBM Certified, Analysis and Software Development Technologist')
def perfil(c):
    o=titulo('01','Engineering Profile',c)
    o+=box(0,54,430,250,c)+''.join(t(24,90+i*23,l,14,c['fg'] if i<4 else c['mu']) for i,l in enumerate(['Software Engineer focused on enterprise','systems, backend services, internal','platforms, operational automation, data','workflows and business reporting.','',
        'Stack detected across the codebase:','TypeScript, Node.js, React, C#, PHP 8,','Kotlin, SQL, Power BI, Docker and Nginx.']))
    for i,(k,v,col) in enumerate([('Primary focus',['Business software, backend services,','data workflows'],R),('Interface work',['React, Ant Design, Tailwind CSS, WinForms,','Electron, Android'],'#38bdf8'),
        ('Data work',['SQL, CSV, Excel, Power BI, charts,','PDF generation'],'#f59e0b'),('System delivery',['APIs, authentication, file uploads,','reports, mobile sync'],'#22c55e')]):
        y=54+i*64; o+=box(442,y,458,58,c)+f'<rect x="442" y="{y+12}" width="4" height="34" rx="2" fill="{col}"/>'+t(462,y+34,k,13,c['fg'],800)+''.join(t(590,y+25+j*18,l,12,c['mu']) for j,l in enumerate(v))
    return o
save('profile',306,perfil,'Engineering profile: business software, backend services, data workflows, interfaces and system delivery')
def cred(c):
    o=titulo('02','Credentials',c)
    for i,(a,b,col) in enumerate([('IBM','Certified','#0f62fe'),('DevOps','Docker and CI/CD','#2496ed'),('Cloud','Specialist','#38bdf8'),('Technologist','Analysis and Software Dev.','#a78bfa')]):
        x0=i*228; o+=box(x0,54,216,92,c)+f'<rect x="{x0}" y="54" width="216" height="5" rx="2" fill="{col}"/>'+t(x0+20,101,a,21,c['fg'],800)+t(x0+20,124,b,12,c['mu'])
    return o
save('credentials',148,cred,'Credentials: IBM Certified, DevOps, Cloud Specialist, Analysis and Software Development Technologist')
def lista(s,col): return [(n,col) for n in s.split(',')]
def mapa(c):
    o=titulo('03','Technology Map',c)
    G=[('Languages','TypeScript,JavaScript,C#,PHP,Kotlin,SQL,Python','#3178c6'),('Frontend and Desktop','React,Vite,Ant Design,Tailwind CSS,React Router,Electron,Windows Forms','#38bdf8'),
       ('Backend','Node.js,Express,PHP 8,Meteor,JWT,Socket.IO,bcrypt,Multer,node-cron','#22c55e'),('Mobile','Android,Jetpack Compose,Material 3,Hilt,Room,Retrofit,DataStore','#3ddc84'),
       ('Databases','MySQL,MariaDB,SQL Server,MongoDB,SQLite Room,PostgreSQL','#f59e0b'),('Infrastructure and Tooling','Docker,Docker Compose,Nginx,Composer,Gradle,npm,ESLint,Prettier','#a78bfa')]
    for i,(h,s,col) in enumerate(G):
        a=(i%2)*456; b=54+(i//2)*150; o+=box(a,b,444,140,c)+f'<rect x="{a+18}" y="{b+18}" width="10" height="10" rx="3" fill="{col}"/>'+t(a+36,b+28,h,15,c['fg'],800)+chips(a+18,b+42,410,lista(s,col),c)
    return o
save('technology',496,mapa,'Technology map: languages, frontend and desktop, backend, mobile, databases, infrastructure and tooling')
def cap(c):
    o=titulo('04','Delivery Capabilities',c)
    for i,(h,d,col) in enumerate([('Manual de Usuario',['Guides and step-by-step','documentation for users.'],'#38bdf8'),('Dashboard',['Indicators and charts','for daily decisions.'],'#f97316'),('Reportes',['Business reports in','Excel and PDF.'],'#60a5fa'),
        ('Configuracion',['Settings, roles and','parameters per area.'],'#94a3b8'),('Seguridad',['Authentication, permissions','and protected uploads.'],R),('Analitica',['Data analysis with','SQL and Power BI.'],'#facc15')]):
        a=(i%3)*304; b=54+(i//3)*122; o+=box(a,b,292,112,c)+f'<circle cx="{a+34}" cy="{b+34}" r="16" fill="{col}" opacity="0.18"/><circle cx="{a+34}" cy="{b+34}" r="6" fill="{col}"/>'+t(a+60,b+39,h,16,c['fg'],800)+''.join(t(a+20,b+74+j*18,l,12,c['mu']) for j,l in enumerate(d))
    return o
save('capabilities',288,cap,'Delivery capabilities: user manuals, dashboards, reports, configuration, security, analytics')
def datos(c):
    o=titulo('05','Data and Reporting Tools',c)
    o+=box(0,54,444,120,c)+t(18,82,'Analytics and Visualization',15,c['fg'],800)+chips(18,98,410,lista('Power BI,Chart.js,Recharts,MPAndroidChart','#f59e0b'),c)
    o+=box(456,54,444,120,c)+t(474,82,'Files and Documents',15,c['fg'],800)+chips(474,98,410,lista('ExcelJS,XLSX,PhpSpreadsheet,SimpleXLSX,PapaParse,PDFKit,PDF.js','#22c55e'),c)
    return o
save('data',176,datos,'Data and reporting tools')
def proy(c):
    o=titulo('06','Projects',c)
    for i,(n,col,d,tec) in enumerate([('SIGAE','#dc2626',['Administrative platform: accounting,','treasury, payroll and operations.'],'Node.js · Express · React · SQL Server'),('Cash Flow BI','#ea7a1c',['Cash flow indicators and reports','for financial decisions.'],'Power BI · SQL'),
        ('Access Control','#7c4ddb',['Registration and control of','access for people.'],'C# · .NET · SQL'),('Field Ops App','#0f9d76',['Mobile app for field work','with data synchronization.'],'Android · Kotlin')]):
        a=(i%2)*456; b=54+(i//2)*150
        o+=f'<rect x="{a}" y="{b}" width="444" height="138" rx="16" fill="{col}"/>'+t(a+420,b+82,n[:2].upper(),72,'#ffffff',800,'text-anchor="end" opacity="0.22"')+t(a+22,b+42,n,22,'#ffffff',800)+''.join(t(a+22,b+68+j*19,l,13,'#ffffff') for j,l in enumerate(d))+t(a+22,b+122,tec,11,'#ffffff',700)
    return o
save('projects',344,proy,'Projects: SIGAE, Cash Flow BI, Access Control, Field Ops App')
def cierre(c): return titulo('07','GitHub Analytics',c)
save('analytics',42,cierre,'GitHub Analytics')
