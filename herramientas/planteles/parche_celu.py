# Tablas y resultados en celulares: nada se sale ni se corre para el costado. Se corre último, después de parche_ayudas.py
R='/home/claude/'
f=R+'master-futbol/index.html';s=open(f).read()
n=s.count('<table class="t">${cabTabla()}');assert n>=2,n
s=s.replace('<table class="t">${cabTabla()}','<table class="t tp">${cabTabla()}')
css="""/* celular: las tablas y los resultados entran justos */
.partido>*{min-width:0}.partido>div:not(.res):not(.gl){display:flex}.partido .loc{max-width:100%}.partido .eq{min-width:0;max-width:100%}
.tp{table-layout:fixed}.tp th:first-child{width:34px}.tp th.n:nth-child(n+3){width:42px}.tp th:nth-child(10){width:50px}.tp th:nth-child(11){width:116px}.tp td:nth-child(2){max-width:none;overflow:hidden}.tp .eq:not(:last-child){max-width:calc(100% - 30px)}
@media(max-width:899px){
.t:not(.tp) td{white-space:normal;padding-left:6px;padding-right:6px}.t:not(.tp) td.n{white-space:nowrap}
.tp th,.tp td{padding-left:3px;padding-right:3px}.tp th:first-child{width:28px}.tp th.n:nth-child(n+3){width:26px}.tp th:nth-child(9){width:35px}.tp th:nth-child(10){width:40px}.tp td:nth-child(2){padding-left:7px}.tp .eq{gap:6px}.tp td{font-size:13.5px}.tp td.pts{font-size:18px}
.partido{grid-template-columns:minmax(0,1fr) 50px minmax(0,1fr);gap:7px;padding:5px 8px}.partido .gl{grid-template-columns:minmax(0,1fr) 50px minmax(0,1fr);gap:7px}.partido .eq{gap:6px;font-size:13px;line-height:1.15}.partido .eq span{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;white-space:normal}
}
@media(min-width:641px) and (max-width:899px){.liga-grid{grid-template-columns:minmax(0,1fr) minmax(320px,1.12fr);gap:14px}}
"""
i=s.index("/* Mi club: los retos */");s=s[:i]+css+s[i:]
# el nombre de los cansados no puede usar la clase .can, que es la pantalla Cantera
a="${mcEn(k)<68?'can':''}";assert s.count(a)==1;s=s.replace(a,"${mcEn(k)<68?'cans':''}")
a=".ju .can{color:#FFD7A0}";assert s.count(a)==1;s=s.replace(a,".ju .cans{color:#FFD7A0}")
open(f,'w').write(s);print('celu ok',n)
