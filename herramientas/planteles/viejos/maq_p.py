exec(open('/home/claude/scripts/maq.py').read())
OUT='/home/claude/img/'
P=U['t1'];N=U['t2'];LIV=U['t3'];DEF=U['t4'];RAC=U['t5'];TOR=U['t6'];DAN=U['t8'];CL=U['t10']
RIV=busca('River Plate','ARG');GEN=busca('Genk','BEL');CP=busca('Cerro Porteño','PAR')
# dorsal, nombre, puesto, edad, nivel, corto
S=[(29,'Washington Aguerre','P',34,73,'Aguerre'),(1,'Sebastián Britos','P',39,67,'Britos'),
(34,'Nahuel Herrera','D',22,74,'Herrera'),(2,'Germán Pezzella','D',36,74,'Pezzella'),(15,'Maximiliano Olivera','D',35,73,'Olivera'),(6,'Lucas Ferreira','D',27,72,'Ferreira'),(4,'Franco Romero','D',32,71,'Romero'),(26,'Thiago Espinosa','D',22,69,'Espinosa'),
(10,'Leonardo Fernández','M',28,79,'L. Fernández'),(13,'Eduardo Darias','M',29,74,'Darias'),(5,'Eric Remedi','M',32,73,'Remedi'),(21,'Jesús Trindade','M',34,73,'Trindade'),(8,'Nicolás Fernández','M',29,72,'N. Fernández'),(18,'Germán Barbas','M',19,64,'Barbas'),
(19,'Matías Arezo','A',24,76,'Arezo'),(99,'Abel Hernández','A',36,75,'Hernández'),(33,'Jonathan Rodríguez','A',33,74,'J. Rodríguez'),(7,'Javier Cabrera','A',35,71,'Cabrera'),(9,'Facundo Batista','A',28,71,'Batista'),(11,'Leonel Jaime','A',20,70,'Jaime'),(77,'Luis Angulo','A',23,69,'Angulo')]
SD={s[0]:s for s in S}
total=sum(valor(s[4],s[3]) for s in S)
X='<button class="x" aria-label="Cerrar">×</button>'
base=open(OUT+'tel-ficha1.html').read()
def panel(inner):
    i=base.index('<aside id="panel"');j=base.index('</aside>',i)+8
    b=base[:i]+f'<aside class="pn">{inner}</aside>'+base[j:]
    b=re.sub(r'url\("?(?!data:|fuentes/)[^)]*fuentes/([^)"]+)"?\)',r'url(fuentes/\1)',b)
    return b.replace('</head>',f'<style>{CSS2}</style></head>')
def jf(s,ok='',con=True): return f'<div class="jf {ok}"><span class="d">{s[0]}</span><span class="no">{s[1]}</span><span class="r suave">{s[3]}</span><span class="nv">{s[4]}</span>'+(f'<span class="r v">{plata(valor(s[4],s[3]))}</span>' if con else '')+'</div>'
cab=lambda n:f'<div class="pn-cab">{E(P,46,54)}<div><h1>Peñarol</h1><p>Primera División de Uruguay, nivel <b>74</b></p></div>{X}</div><nav class="pes"><button class="{"si" if n==0 else ""}">El club</button><button class="{"si" if n==1 else ""}">Plantel</button><button>Temporadas</button></nav>'
def grupo(t,k): return f'<div class="lin"><span>{t}</span></div>'+''.join(jf(s) for s in S if s[2]==k)
O={}
O['p1']=panel(cab(1)+f'<div class="pl"><div class="jf enc" style="margin-top:4px"><span></span><span>{len(S)} jugadores valen {plata(total)}</span><span class="r">Edad</span><span class="r">Nivel</span><span class="r">Valor</span></div>'+grupo('Arqueros','P')+grupo('Defensas','D')+grupo('Volantes','M')+grupo('Delanteros','A')+'</div>')
a=SD[19]
O['p2']=panel(f'''<div class="jg">{PEN(19,86)}<div><h1>Matías Arezo</h1><p>Delantero, 24 años<br>Uruguay, 1,77 m</p></div>{X}</div>
<div class="datos"><div><b>76</b><span>nivel</span></div><div><b>81</b><span>puede llegar a</span></div><div><b>{plata(valor(76,24))}</b><span>vale hoy</span></div><div><b>2029</b><span>fin del contrato</span></div></div>
<table class="tt"><thead><tr><th>En tu partida</th><th class="r">PJ</th><th class="r">Goles</th><th class="r">Nivel</th></tr></thead><tbody>
<tr><td><span class="cl">{E(P,20,24)}2029 Peñarol</span></td><td class="r">14</td><td class="r">9</td><td class="r">76</td></tr>
<tr><td><span class="cl">{E(P,20,24)}2028 Peñarol</span></td><td class="r">33</td><td class="r">19</td><td class="r">75</td></tr>
<tr><td><span class="cl">{E(P,20,24)}2027 Peñarol</span></td><td class="r">31</td><td class="r">14</td><td class="r">73</td></tr>
<tr><td class="suave">Antes de tu partida</td><td class="r">220</td><td class="r">78</td><td class="r"></td></tr></tbody></table>''')
O['p2']=O['p2'].replace('Temporada 2027','Temporada 2029').replace('24 años<br>','26 años<br>').replace('2029</b><span>fin','2031</b><span>fin').replace(plata(valor(76,24)),plata(valor(76,26))).replace('>81<','>80<')
def topc(h,btn='',plataT=True): return f'<header class="mc-top"><button class="casa" aria-label="Inicio">{CASA}</button><div class="mc-yo">{E(P,34,40)}<div><b>Peñarol</b><span>{h}</span></div></div>'+(f'<div class="mc-pl"><b>US$ 6,2 M</b><span>para fichar</span></div>' if plataT else '<div class="mc-pl"></div>')+btn+'</header>'
def tabs(k): return '<nav class="tabs">'+''.join(f'<button aria-current="{str(t==k).lower()}">{t}</button>' for t in['La semana','Equipo','Mercado','Tabla','Mi club'])+'</nav>'
def mc(k,cont,h='2.º en la liga, fecha 11 de 15',btn=''): return pag(f'<div class="mc">{topc(h,btn)}{tabs(k)}<main class="cont">{cont}</main></div>')
# pases del simulador
def pase(j,p,e,a,b,v): return f'<div class="ps"><span class="no"><b>{j}</b><small>{p}, {e} años</small></span>{E(a,26,30)}<span class="fl">{ICO("<path d=\'M5 12h14M13 6l6 6-6 6\'/>",18)}</span>{E(b,26,30)}<span class="r num">{v}</span></div>'
O['p3']=pag(f'''<div class="mc" style="grid-template-rows:auto 1fr"><header class="mc-top"><button class="casa" aria-label="Inicio">{CASA}</button><div class="mc-yo"><div><b>Libro de pases</b><span>Entre la temporada 2027 y la 2028</span></div></div><div class="mc-pl"></div><button class="btn prim">Empezar la 2028</button></header>
<main class="cont" style="padding-top:2px"><div class="chips linea" style="margin-bottom:10px"><button class="chip" aria-pressed="true">Uruguay</button><button class="chip" aria-pressed="false">Argentina</button><button class="chip" aria-pressed="false">Brasil</button><button class="chip" aria-pressed="false">Todo el mundo</button></div>
<div class="p3"><section class="pp"><h2>Los más caros</h2>{pase('Nahuel Herrera','Defensa',22,P,RIV,'US$ 4,8 M')}{pase('Kevin Amaro','Defensa',23,LIV,GEN,'US$ 3,1 M')}{pase('Salomón Rodríguez','Delantero',27,TOR,N,'US$ 1,6 M')}{pase('Lucas Agazzi','Delantero',22,DEF,P,'US$ 1,4 M')}{pase('Renzo Machado','Delantero',21,LIV,CP,'US$ 1,1 M')}</section>
<section class="pp"><h2>Cómo quedaron</h2>
<div class="cq">{E(N,24,28)}<span class="no">Nacional</span><span class="num sb">▲ 76</span></div><div class="cq">{E(P,24,28)}<span class="no">Peñarol</span><span class="num bj">▼ 73</span></div><div class="cq">{E(DEF,24,28)}<span class="no">Defensor Sporting</span><span class="num bj">▼ 65</span></div><div class="cq">{E(LIV,24,28)}<span class="no">Liverpool</span><span class="num bj">▼ 66</span></div><div class="cq">{E(DAN,24,28)}<span class="no">Danubio</span><span class="num sb">▲ 63</span></div></section></div></main></div>''','''.p3{display:grid;grid-template-columns:1.75fr 1fr;gap:14px}.p3 .pp{padding:12px 16px 4px}
.ps{display:grid;grid-template-columns:minmax(0,1fr) 28px 20px 28px 92px;align-items:center;gap:8px;min-height:43px;border-top:1px solid var(--linea);font-size:14px}.ps b{font-weight:600}.ps small{display:block;font-size:12px;color:var(--texto2);line-height:1.2}.ps .fl{color:var(--texto2);display:flex}.ps .num{font-size:19px;text-align:right}
.cq{display:grid;grid-template-columns:28px 1fr auto;gap:10px;align-items:center;min-height:43px;border-top:1px solid var(--linea);font-size:14px}.cq .num{font-size:19px}.sb{color:var(--sube)}.bj{color:var(--baja)}''')
# elegir club
def cl(t,lv,pl,ob,dif,s=0): return f'<button class="ec {"si" if s else ""}">{E(t,52,60)}<b>{t["n"]}</b><span class="lvl"><i class="num">{lv}</i> nivel</span><span>Fichajes: {pl}</span><span class="ob"><small>Te piden</small>{ob}</span></button>'
O['c1']=pag(f'''<div class="mc" style="grid-template-rows:auto 1fr"><header class="mc-top"><button class="casa" aria-label="Inicio">{CASA}</button><div class="mc-yo"><div><b style="font-size:26px">¿A quién vas a dirigir?</b></div></div><div class="mc-pl"></div><button class="btn prim">Firmar con Danubio</button></header>
<main class="cont" style="padding-top:4px"><div class="chips linea" style="margin-bottom:12px"><button class="chip" aria-pressed="true">Primera de Uruguay</button><button class="chip" aria-pressed="false">Segunda de Uruguay</button><button class="chip" aria-pressed="false">Otro país</button></div>
<div class="ecs">{cl(P,74,'US$ 6 M','Salir campeón',3)}{cl(DAN,61,'US$ 900 mil','Terminar entre los 8 primeros',2,1)}{cl(LIV,68,'US$ 2 M','Entrar a una copa',2)}{cl(CL,58,'US$ 500 mil','No descender',1)}{cl(RAC,63,'US$ 1 M','Terminar entre los 8 primeros',2)}</div></main></div>''','''.ecs{display:flex;gap:12px;height:252px}.ec .ob small{display:block;font-weight:400;color:var(--texto2);font-size:12px}.ec{flex:none;width:176px;border:2px solid transparent;border-radius:16px;background:var(--panel);display:flex;flex-direction:column;align-items:flex-start;gap:3px;padding:14px;text-align:left;font-size:13px;color:var(--texto2);line-height:1.35}
.ec.si{border-color:var(--texto);background:var(--resalta)}.ec b{font:800 22px/1 var(--tit);color:var(--texto);margin-top:8px}.ec i{font-style:normal;font-size:24px;color:var(--texto);margin-right:2px}.ec .ob{margin-top:auto;color:var(--texto);font-weight:600}''')
# la semana
forma=lambda s:'<div class="forma2">'+''.join(f'<i class="{c}">{c}</i>' for c in s)+'</div>'
O['c2']=mc('La semana',f'''<div class="sem"><section class="pp" style="display:flex;flex-direction:column"><h2>Sábado, fecha 12, en el Campeón del Siglo</h2><div class="duelo" style="margin:auto 0"><div>{E(P,64,74)}<b>Peñarol</b><small>2.º, 24 puntos</small>{forma('GGEGG')}</div><div class="suave" style="font:800 24px/1 var(--tit)">vs.</div><div>{E(DEF,64,74)}<b>Defensor Sporting</b><small>5.º, 17 puntos</small>{forma('PGEGP')}</div></div></section>
<section class="pp"><h2>Antes del partido</h2>
<div class="fila"><span>River Plate ofrece <b>US$ 4,2 M</b> por Nahuel Herrera</span><button class="btn chico">Responder</button></div>
<div class="fila"><span>Leonardo Fernández está cansado: 5 partidos en 16 días</span><button class="btn chico">Cambiarlo</button></div>
<div class="fila"><span>Gonzalo Gelini se lesionó. Vuelve en 2 fechas</span></div>
<div class="fila"><span><span class="suave">La directiva te pidió</span><br>Salir campeón. Estás a 2 puntos de Nacional</span></div></section></div>''',btn='<button class="btn prim">Jugar la fecha 12</button>')
# equipo
XI=[(29,8,50),(4,27,86),(2,24,62),(34,24,38),(15,27,14),(13,43.5,77),(5,40,50),(10,58,27),(33,74,82),(19,80,50),(7,74,18)]
CAN='<svg class="f" viewBox="0 0 520 260" preserveAspectRatio="none" aria-hidden="true">'+''.join(f'<rect x="{i*65}" y="0" width="65" height="260" fill="#23754C"/>' for i in range(0,8,2))+'<g fill="none" stroke="#F2F4F8" stroke-opacity=".38" stroke-width="1.6"><path d="M8 8H512V252H8z M8 70H76V190H8 M8 102H32V158H8 M260 8V252"/><path d="M512 70H444V190H512 M512 102H488V158H512"/></g></svg>'
def ju(n,x,y,w,sel): s=SD[n];return f'<div class="ju {"sel" if n==sel else ""}" style="left:{x}%;top:{y}%">{(ARQ if s[2]=="P" else PEN)(n,w)}<span>{s[5]} <em>{s[4]}</em></span></div>'
def equipo(w): 
    ban=[1,6,26,21,8,18,99,9,11,77]
    return f'''<div class="cancha">{CAN}<i class="circ"></i>{''.join(ju(n,x,y,w,10) for n,x,y in XI)}</div>'''
sup=''.join(jf(SD[n],'ok' if n==8 else '',False) for n in[8,21,18,6,26,1,99,9,11,77])
formas=lambda:'<div class="chips linea" style="margin:0 0 8px"><button class="chip" aria-pressed="true">4-3-3</button><button class="chip" aria-pressed="false">4-4-2</button><button class="chip" aria-pressed="false">Otra</button></div>'
O['c3']=mc('Equipo',f'<div class="eq2">{equipo(38)}<div class="sup">{formas()}<div class="pp"><h2 style="margin:6px 12px 8px;font-size:16px">¿Quién entra por L. Fernández?</h2>{sup}</div></div></div>',h='Equipo de nivel 74',btn='<button class="btn prim">Guardar equipo</button>')
# mercado
def mf(t,n,pu,e,lv,h,v): return f'<div class="mf">{E(t,26,30)}<span class="no">{n}<small>{t["n"]}</small></span><span class="suave">{pu}</span><span class="r suave">{e}</span><span class="r nv">{lv}</span><span class="suave r">hasta {h}</span><span class="r num" style="font-size:18px">{plata(valor(lv,e))}</span></div>'
O['c4']=mc('Mercado',f'''<div class="filtros"><div class="busca">{ICO('<circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/>',18)}Nombre o club</div><button class="chip" aria-pressed="true">Delanteros</button><button class="chip" aria-pressed="true">Hasta US$ 6,2 M</button><button class="chip" aria-pressed="false">Más filtros</button></div>
<div class="pp" style="padding:4px 2px"><div class="mf enc"><span></span><span>Jugador</span><span></span><span class="r">Edad</span><span class="r">Nivel</span><span class="r">Puede llegar</span><span class="r">Valor</span></div>
{mf(TOR,'Salomón Rodríguez','DEL',27,72,73)}{mf(DEF,'Lucas Agazzi','DEL',22,69,77)}{mf(LIV,'Renzo Machado','DEL',21,67,76)}{mf(TOR,'Nahuel da Silva','DEL',22,68,75)}{mf(RAC,'Rodrigo Dudok','DEL',19,60,74)}</div>'''.replace("mf(","mf("))if False else ''
def mm(*a): return mf(a[0],a[1],'DEL',a[2],a[3],a[4],0)
O['c4']=mc('Mercado',f'''<div class="filtros"><div class="busca">{ICO('<circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/>',18)}Nombre o club</div><button class="chip" aria-pressed="true">Delanteros</button><button class="chip" aria-pressed="true">Me alcanza la plata</button><button class="chip" aria-pressed="false">Más filtros</button></div>
<div class="pp" style="padding:4px 2px"><div class="mf enc"><span></span><span>Jugador</span><span></span><span class="r">Edad</span><span class="r">Nivel</span><span class="r">Puede llegar</span><span class="r">Valor</span></div>{mm(TOR,'Salomón Rodríguez',27,72,73)}{mm(DEF,'Lucas Agazzi',22,69,77)}{mm(LIV,'Renzo Machado',21,67,76)}{mm(TOR,'Nahuel da Silva',22,68,75)}{mm(RAC,'Rodrigo Dudok',19,60,74)}</div>''',btn='<button class="btn">Vender</button>')
# oferta
VAG=valor(69,22)
O['c5']=mc('Mercado',f'''<div class="of"><section class="pp" style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;gap:12px;align-items:center">{camis('#5B2D8E','#5B2D8E',11,72,'lisa')}<div><b style="font:800 25px/1 var(--tit);display:block">Lucas Agazzi</b><span class="suave" style="font-size:13px;display:flex;gap:6px;align-items:center;margin-top:5px">{E(DEF,18,21)}Defensor Sporting</span></div></div>
<div class="datos" style="margin:4px 0 0"><div><b>22</b><span>años</span></div><div><b>69</b><span>nivel</span></div><div><b>77</b><span>puede llegar</span></div></div>
<p style="margin:auto 0 0;font-size:13px;line-height:1.4" class="suave">Delantero por derecha. Tenés 7 delanteros y él sería el segundo más joven.</p></section>
<section class="pp"><h2>Tu oferta a Defensor Sporting</h2><div class="of-m"><button class="paso" aria-label="Menos">−</button><div class="cifra">US$ 1,9 M</div><button class="paso" aria-label="Más">+</button></div>
<div class="regla"><i style="left:0;width:40%;border-radius:99px 0 0 99px;background:#34508A"></i><i style="left:40%;width:30%;background:#4A6BB3"></i><i style="left:70%;right:0;border-radius:0 99px 99px 0;background:#6F93DE"></i><u style="left:52%"></u><span style="left:20%;top:20px">Dicen que no</span><span style="left:55%;top:20px">Lo piensan</span><span style="left:85%;top:20px">Aceptan</span></div>
<div style="display:flex;align-items:center;gap:14px;border-top:1px solid var(--linea);padding-top:12px"><span style="flex:1;font-size:13.5px;line-height:1.4">Si sale, te quedan <b>US$ 4,3 M</b>.<br><span class="suave">Vale {plata(VAG)}. Quiere un contrato de 4 años.</span></span><button class="btn prim" style="min-height:50px;font-size:21px">Mandar la oferta</button></div></section></div>''',btn='<button class="btn">Volver</button>')
# responder
vh=valor(74,22)
O['c6']=mc('La semana',f'''<div class="of" style="grid-template-columns:1fr 300px"><section class="pp" style="display:flex;flex-direction:column"><div style="display:flex;align-items:center;gap:16px">{E(RIV,58,66)}<div><span class="suave" style="font-size:14px">River Plate quiere a Nahuel Herrera y ofrece</span><b style="font:800 46px/1 var(--tit);display:block;margin-top:4px">US$ 4,2 M</b></div></div>
<div class="fila" style="margin-top:14px;border-top:1px solid var(--linea)"><span>Vale {plata(vh)}</span></div><div class="fila"><span>Él quiere irse: ganaría el doble</span></div><div class="fila"><span>Tu defensa bajaría de 74 a 73</span></div></section>
<section class="pp" style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;gap:12px;align-items:center">{PEN(34,66)}<div><b style="font:800 23px/1 var(--tit);display:block">Nahuel Herrera</b><span class="suave" style="font-size:13px">Defensa, 22 años, nivel 74</span></div></div><div style="margin-top:auto;display:grid;gap:8px"><button class="btn prim" style="min-height:48px">Pedir US$ 5 M</button><button class="btn" style="min-height:44px">Venderlo en US$ 4,2 M</button><button class="btn" style="min-height:44px;border-color:transparent">No se vende</button></div></section></div>''')
O['c3t']=O['c3'].replace('</style>','.eq2{grid-template-columns:minmax(0,1fr) 330px}.ju .cam{width:72px;height:auto}.ju span{font-size:15px;margin-top:3px}.ju em{font-size:18px}.ju{width:140px}.sup .jf{min-height:52px;font-size:15px;grid-template-columns:32px minmax(0,1fr) 34px 36px}.circ{width:150px}.mc-top{padding:18px 32px 12px}.tabs{padding:0 32px}.cont{padding:24px 32px 32px}</style>')
if __name__=='__main__':
    for k,v in O.items(): open(OUT+'n-'+k+'.html','w').write(v)
