f='/home/claude/master-futbol/index.html';s=open(f).read()
h=open('/home/claude/scripts/hinchas.js').read()
def hr(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a);h=h.replace(a,b)
hr("juegan hasta en patas","juegan hasta descalzos")
hr("d=>`Voy a la cancha igual, por costumbre y por el choripán. El equipo acompaña poco.`","rio(d=>`Voy a la cancha igual, por costumbre y por el choripán. El equipo acompaña poco.`)")
hr("Yo pondría a los pibes.","Yo pondría a los juveniles.")
hr("Los pibes que hoy","Los chicos que hoy")
hr("fue el mejor de los nuestros. Imaginate.","fue el mejor de los nuestros. Con eso digo todo.")
hr("Hay que cortar esta mufa.","Hay que cortar esta mala racha.")
hr("Ayer en el trabajo me cargaban.","Ayer en el trabajo se reían de nosotros.")
hr("todo el verano y nosotros","toda la pretemporada y nosotros")
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
i=s.index("// elige una plantilla por año, fecha y clave;");j=s.index("// lo que dice la gente: cada plantilla");s=s[:i]+s[j:]
i=s.index("// lo que dice la gente: cada plantilla");j=s.index("// partidos de copa jugados en una fecha dada")
s=s[:i]+h+s[j:]
# el número de la liga, al empezar cada portal
rep("function portalFecha(ligaId){\n","const ponerOrd=id=>{ptOrd=Math.max(0,ligas().findIndex(l=>l.id===id));};\nfunction portalFecha(ligaId){\n  ponerOrd(ligaId);\n")
rep("  const id=ligaId||ui.liga,h=S.hist[S.hist.length-1];if(!h","  const id=ligaId||ui.liga,h=S.hist[S.hist.length-1];ponerOrd(id);if(!h")
# puntero
rep("dato(`${nombre(L0.id)}, nuevo puntero`,","dato(vari('nuevoP',f,[`${nombre(L0.id)}, nuevo puntero`,`Cambió la punta: ${nombre(L0.id)}`,`${nombre(L0.id)} se sube a lo más alto`,`Hay líder nuevo: ${nombre(L0.id)}`,`${nombre(L0.id)} desbancó a ${nombre(P0.id)}`]),")
i=s.index("      const tx=gap?`Tiene ${L0.pts} puntos");j=s.index("\n",s.index("dato(`${nombre(L0.id)} sigue arriba`",i))
s=s[:i]+"""      const res=r?fraseRes(r):'';
      const tx=!gap?vari('igual',f,[`Comparte los ${L0.pts} puntos con ${nombre(L1.id)} y queda primero por diferencia de gol.`,`Tiene los mismos ${L0.pts} puntos que ${nombre(L1.id)}. Lo que los separa es la diferencia de gol.`,`${nombre(L1.id)} lo alcanzó en ${L0.pts} puntos, pero la diferencia de gol lo deja arriba.`])
        :dg>0&&r?vari('estira',f,[`Tiene ${L0.pts} puntos, ${cant(gap,'punto')} más que ${nombre(L1.id)}. Esta fecha estiró la ventaja: ${res}.`,`${Mayus(res)} y ahora le saca ${cant(gap,'punto')} a ${nombre(L1.id)}.`,`Fecha redonda: ${res} y la diferencia con ${nombre(L1.id)} subió a ${cant(gap,'punto')}.`,`Se aleja. ${Mayus(res)} y suma ${L0.pts}; ${nombre(L1.id)} quedó en ${L1.pts}.`])
        :dg<0&&r?vari('acerca',f,[`Tiene ${L0.pts} puntos, ${cant(gap,'punto')} más que ${nombre(L1.id)}. ${Mayus(res)} y se le acercaron.`,`${Mayus(res)} y ${nombre(L1.id)} quedó a ${cant(gap,'punto')}.`,`La ventaja se achicó: ${res} y ahora son ${cant(gap,'punto')} sobre ${nombre(L1.id)}.`])
        :vari('sigue',f,[`Tiene ${L0.pts} puntos, ${cant(gap,'punto')} más que ${nombre(L1.id)}.`,`Suma ${L0.pts} y ${nombre(L1.id)}, el que lo sigue, ${L1.pts}.`,`${nombre(L1.id)} no pudo descontar y sigue a ${cant(gap,'punto')}.`,...(r?[`${Mayus(res)} y mantiene ${cant(gap,'punto')} de diferencia sobre ${nombre(L1.id)}.`]:[])]);
      dato(vari('sigueT',f,[`${nombre(L0.id)} sigue arriba`,`${nombre(L0.id)} no suelta la punta`,`Manda ${nombre(L0.id)}`,`${nombre(L0.id)}, primero con ${L0.pts}`,`Todos persiguen a ${nombre(L0.id)}`,`La punta es de ${nombre(L0.id)}`,`${nombre(L0.id)} mira a todos desde arriba`]),tx,[L0.id,L1.id],dg>0?42:dg<0?48:38);"""+s[j:]
rep("if(r)dato(`Arrancó la liga`,`${nombre(L0.id)} ${fraseRes(r,1)} y es el primer puntero del torneo.`","if(r)dato(vari('arranca',f,[`Arrancó la liga`,`Primera fecha, primer líder`,`Se puso en marcha el torneo`,`Buen debut de ${nombre(L0.id)}`]),vari('arrancaT',f,[`${nombre(L0.id)} ${fraseRes(r,1)} y es el primer puntero del torneo.`,`El mejor arranque fue el de ${nombre(L0.id)}, que ${fraseRes(r,1)}.`,`${nombre(L0.id)} ${fraseRes(r,1)} y encabeza la primera tabla.`])")
# goleada
rep("dato(`Goleada de ${nombre(gol[w])}`,`${Mayus(fraseRes(deEquipo(gol[w],[gol]),1))}${gol[w]===gol[0]?' en su cancha':' de visitante'}.${top&&top[1]>=2?` ${top[0].n} hizo ${cant(top[1],'gol','goles')}.`:''}`",
"dato(vari('gol',f,[`Goleada de ${nombre(gol[w])}`,`${nombre(gol[w])} no tuvo piedad`,`Paliza de ${nombre(gol[w])}`,`${nombre(gol[w])} lo resolvió por goleada`,`Festival de goles de ${nombre(gol[w])}`,`Tarde para olvidar de ${nombre(gol[1-w])}`]),vari('golT',f,[`${Mayus(fraseRes(deEquipo(gol[w],[gol]),1))}${gol[w]===gol[0]?' en su cancha':' de visitante'}.`,`${gol[w]===gol[0]?'En su cancha':'De visitante'}, ${fraseRes(deEquipo(gol[w],[gol]),1)}. Fue la mayor diferencia de la fecha.`,`Fue ${Math.max(gol[2],gol[3])}-${Math.min(gol[2],gol[3])} ante ${nombre(gol[1-w])}${gol[w]===gol[0]?', frente a su gente':', y de visitante'}.`])+(top&&top[1]>=2?` ${top[0].n} hizo ${cant(top[1],'gol','goles')}.`:'')")
rep("dato(`El partido con más goles`,`${nombre(mg[0])} ${mg[2]}-${mg[3]} ${nombre(mg[1])}: ${mg[2]===mg[3]?'un empate de ida y vuelta':`ganó ${nombre(mg[2]>mg[3]?mg[0]:mg[1])} en un partido abierto`}.`","dato(vari('mg',f,[`El partido con más goles`,`${Mayus(cant(mg[2]+mg[3],'gol','goles'))} en un solo partido`,`El partidazo de la fecha`,`No faltaron goles`]),`${nombre(mg[0])} ${mg[2]}-${mg[3]} ${nombre(mg[1])}: ${mg[2]===mg[3]?vari('mgE',f,['un empate de ida y vuelta','ninguno se guardó nada','un punto para cada uno y aplausos para los dos']):vari('mgG',f,[`ganó ${nombre(mg[2]>mg[3]?mg[0]:mg[1])} en un partido abierto`,`se lo llevó ${nombre(mg[2]>mg[3]?mg[0]:mg[1])} después de un ida y vuelta`,`tres puntos para ${nombre(mg[2]>mg[3]?mg[0]:mg[1])} en una lluvia de goles`])}.`")
rep("dato(`Batacazo de ${nombre(sorp.w)}`,`Nadie lo esperaba: ${fraseRes(deEquipo(sorp.w,[sorp.m]))}.","dato(vari('bat',f,[`Batacazo de ${nombre(sorp.w)}`,`${nombre(sorp.w)} dio la sorpresa`,`El golpe de la fecha`,`${nombre(sorp.w)} hizo tropezar a ${nombre(sorp.l)}`,`Contra todos los pronósticos`]),`${vari('batT',f,['Nadie lo esperaba','Era el partido más desparejo de la fecha y pasó lo impensado','Llegaba como punto y se fue con los tres','Ni sus hinchas lo tenían en los planes'])}: ${nombre(sorp.w)} ${fraseRes(deEquipo(sorp.w,[sorp.m]))}.")
# goleadores
rep("dato(`${ap} llegó a ${x.n} goles`,","dato(vari('hito',f,[`${ap} llegó a ${x.n} goles`,`${ap} ya suma ${x.n}`,`${x.n} goles de ${ap}`,`${ap} no para: ${x.n} goles`]),")
rep("`${x.nom} (${nombre(x.t)}) quedó solo arriba en la tabla de goleadores, con ${x.n}.`","vari('gold',f,[`${x.nom} (${nombre(x.t)}) quedó solo arriba en la tabla de goleadores, con ${x.n}.`,`Con ${x.n}, ${x.nom} es el que más convirtió. Juega en ${nombre(x.t)}.`,`${x.nom}, de ${nombre(x.t)}, pasó a todos y manda con ${x.n} goles.`])")
# rachas
rep("dato(`${nombre(w)} volvió a ganar`,`${Mayus(fraseRes(deEquipo(w,[m])))} y cortó una racha de ${cant(n,'partido')} sin victorias.`","dato(vari('volvio',f,[`${nombre(w)} volvió a ganar`,`Desahogo de ${nombre(w)}`,`${nombre(w)} cortó la mala racha`,`Al fin ganó ${nombre(w)}`]),vari('volvioT',f,[`${Mayus(fraseRes(deEquipo(w,[m])))} y cortó una racha de ${cant(n,'partido')} sin victorias.`,`Llevaba ${cant(n,'partido')} sin festejar y esta vez ${fraseRes(deEquipo(w,[m]))}.`,`Después de ${cant(n,'partido')} sin victorias, ${fraseRes(deEquipo(w,[m]))}.`])")
rep("`${Mayus(fraseRes(deEquipo(mejorG[0],ronda)))}. Es la mejor racha del torneo en este momento.`","`${Mayus(fraseRes(deEquipo(mejorG[0],ronda)))}. ${vari('rachaT',f,['Es la mejor racha del torneo en este momento.','Nadie viene mejor que ellos.','Hoy es el rival que nadie quiere cruzarse.','El envión ya se nota en la tabla.'])}`")
rep("`Lleva ${f} fechas sin perder: ${invictos[0].g} triunfos","`${vari('inv',f,[`Lleva ${f} fechas sin perder`,`Pasaron ${f} fechas y nadie le pudo ganar`,`Todos los demás ya perdieron al menos una vez`])}: ${invictos[0].g} triunfos")
rep("dato(`${nombre(mejorI[0])} no pierde`,`Ya son ${cant(mejorI[1],'partido')} sin derrotas.`","dato(vari('noP',f,[`${nombre(mejorI[0])} no pierde`,`A ${nombre(mejorI[0])} cuesta ganarle`,`${nombre(mejorI[0])}, duro de vencer`]),vari('noPT',f,[`Ya son ${cant(mejorI[1],'partido')} sin derrotas.`,`Hace ${cant(mejorI[1],'partido')} que no se va con las manos vacías.`,`Lleva ${cant(mejorI[1],'partido')} seguidos sumando.`])")
rep("dato(`${nombre(peorP[0])} no levanta`,`Perdió los últimos ${peorP[1]} partidos y está ${pos(peorP[0])}.º.`","dato(vari('noL',f,[`${nombre(peorP[0])} no levanta`,`La caída de ${nombre(peorP[0])}`,`${nombre(peorP[0])} está en problemas`,`Momento difícil para ${nombre(peorP[0])}`]),vari('noLT',f,[`Perdió los últimos ${peorP[1]} partidos y está ${pos(peorP[0])}.º.`,`Encadenó ${cant(peorP[1],'derrota',0,1)} y quedó ${pos(peorP[0])}.º.`,`Son ${cant(peorP[1],'derrota',0,1)} al hilo. Hoy marcha ${pos(peorP[0])}.º.`])")
rep("dato(`${nombre(sinG[0])}, sin ganar`,","dato(vari('sinG',f,[`${nombre(sinG[0])}, sin ganar`,`A ${nombre(sinG[0])} se le niega el triunfo`,`${nombre(sinG[0])} no encuentra la victoria`]),")
rep("dato(`${nombre(df[0].id)}, la defensa más vulnerada`,","dato(vari('df',f,[`${nombre(df[0].id)}, la defensa más vulnerada`,`A ${nombre(df[0].id)} le llegan fácil`,`${nombre(df[0].id)} sufre atrás`]),")
# noticias nuevas y más situaciones para la gente
rep("  // lo que dice la gente: los dos equipos con la situación más fuerte\n","""  // el que más escaló o cayó en la tabla, los arcos en cero, la fecha de los empates y lo que se viene
  if(f>=4&&t0.length){
    let sb=null,bj=null;t.forEach((r,i)=>{const k=t0.findIndex(x=>x.id===r.id)-i;if(k>=3&&(!sb||k>sb[1]))sb=[r.id,k,i+1];if(k<=-3&&(!bj||k<bj[1]))bj=[r.id,k,i+1];});
    const rs=sb&&deEquipo(sb[0],ronda),rb=bj&&deEquipo(bj[0],ronda);
    if(rs)dato(vari('sube',f,[`${nombre(sb[0])} pega un salto`,`${nombre(sb[0])} trepó ${cant(sb[1],'puesto')}`,`El que más subió: ${nombre(sb[0])}`]),`${Mayus(fraseRes(rs))} y pasó del ${sb[2]+sb[1]}.º al ${sb[2]}.º puesto.`,[sb[0]],33+sb[1]*2,'win'+sb[0]);
    if(rb)dato(vari('baja',f,[`${nombre(bj[0])} se cae en la tabla`,`${nombre(bj[0])} perdió ${cant(-bj[1],'puesto')}`,`Fecha cara para ${nombre(bj[0])}`]),`${Mayus(fraseRes(rb))} y bajó del ${bj[2]+bj[1]}.º al ${bj[2]}.º puesto.`,[bj[0]],27-bj[1]*2,'mal'+bj[0]);
  }
  {const ceros=id=>{let n=0;for(let i=f-1;i>=0;i--){const x=deEquipo(id,V.L.rounds[i]);if(!x)continue;if(x.gc)break;n++;}return n;};let b=null;
    for(const r of t){if(!deEquipo(r.id,ronda))continue;const n=ceros(r.id);if(n>=3&&(!b||n>b[1]))b=[r.id,n];}
    if(b)dato(vari('cero',f,[`Arco cerrado en ${nombre(b[0])}`,`A ${nombre(b[0])} no le hacen goles`,`El muro de ${nombre(b[0])}`]),vari('ceroT',f,[`Lleva ${cant(b[1],'partido')} seguidos sin que le conviertan.`,`${Mayus(cant(b[1],'partido'))} al hilo con el arco en cero.`,`Hace ${cant(b[1],'partido')} que su arquero no va a buscar la pelota adentro.`]),[b[0]],26+b[1]*4,'cero');}
  {const em=jug.filter(m=>m[2]===m[3]).length,tg=jug.reduce((a,m)=>a+m[2]+m[3],0),n=jug.length;
    if(n>=5&&em>=n*.6)dato(vari('emp',f,[`La fecha de los empates`,`Nadie se sacó ventaja`,`Puntos repartidos`]),`${Mayus(cant(em,'partido'))} de los ${n<=10?NUM_TXT[n]:n} terminaron igualados.`,[],37);
    else if(n>=5&&tg/n>=3.8)dato(vari('llu',f,[`Lluvia de goles`,`Una fecha para los delanteros`,`Los arqueros, a sufrir`]),`Hubo ${tg} goles en ${n<=10?NUM_TXT[n]:n} partidos.`,[],36);
    else if(n>=5&&tg/n<=1.6)dato(vari('pocos',f,[`Faltaron los goles`,`La fecha de los arqueros`,`Mucha defensa y poco gol`]),`Apenas ${cant(tg,'gol','goles')} en ${n<=10?NUM_TXT[n]:n} partidos.`,[],36);}
  if(f>=4&&V.L.rounds[f]){let b=null;for(const m of V.L.rounds[f]){const a=pos(m[0]),z=pos(m[1]);let cn=null;try{cn=clasicoNombre(m[0],m[1]);}catch(e){}const v=cn?0:a+z;if((cn||(a<=5&&z<=5))&&(!b||v<b.v))b={m,a,z,cn,v};}
    if(b){const[x,y]=b.m;dato(b.cn?vari('vieneC',f,[`Se viene el clásico`,`La próxima hay clásico`,`Semana de clásico`]):vari('viene',f,[`Se viene un partidazo`,`El partido de la próxima fecha`,`Para agendar`,`Duelo de arriba`]),b.cn?`${nombre(x)} recibe a ${nombre(y)} la próxima fecha. Llegan ${b.a}.º y ${b.z}.º.`:vari('vieneT',f,[`${nombre(x)}, ${b.a}.º, recibe a ${nombre(y)}, ${b.z}.º.`,`${nombre(x)} y ${nombre(y)} se cruzan la próxima fecha: están ${b.a}.º y ${b.z}.º.`,`En la cancha de ${nombre(x)}, con ${nombre(y)} de visitante. Van ${b.a}.º y ${b.z}.º.`]),[x,y],b.cn?54:39);}}
  // lo que dice la gente: los dos equipos con la situación más fuerte
""")
rep("  cand.sort((a,b)=>b[4]-a[4]);\n","""  // situaciones de menos peso, para que siempre haya alguien opinando y no hablen siempre los mismos
  for(const r of t){const id=r.id,res=deEquipo(id,ronda),po=pos(id),az=hash(id+'|'+f)%8;if(!res)continue;
    const n=actualSeguidas(r.f,x=>x==='G');if(n>=4)cand.push(['racha',id,{n,r:res},'',41+n]);
    if(f>=4&&po>1&&po<=4&&res.gf>=res.gc)cand.push(['arriba',id,{pos:po,dif:L0.pts-r.pts,q,r:res},'',26+az]);
    else if(f>=6&&po>t.length*.35&&po<t.length*.7)cand.push(['mitad',id,{pos:po,r:res},'',20+az]);
    cand.push([res.gf>res.gc?'gano':res.gf<res.gc?'perdio':'empato',id,{r:res},'',18+az]);}
  cand.sort((a,b)=>b[4]-a[4]);
""")
rep("const m=ronda.find(x=>x[0]===it.equipos[0]&&x[1]===it.equipos[1]);if(m&&m[2]!==m[3]){const w=m[2]>m[3]?m[0]:m[1],g=itemGente('clasicoGano',w,f,{r:deEquipo(w,[m])},`Ganó el clásico`,85);","const m=ronda.find(x=>x[0]===it.equipos[0]&&x[1]===it.equipos[1]);if(m&&m[2]!==m[3]){const per=(hash(m[0])+f)%3===0,w=(m[2]>m[3])!==per?m[0]:m[1],g=itemGente(per?'clasicoPerdio':'clasicoGano',w,f,{r:deEquipo(w,[m])},'',85);")
# cómo viene la temporada: más formas de decirlo, distintas en cada liga
rep("${quedan(q)}.`][f%3]);","${quedan(q)}.`,`Hoy el campeonato tiene dueño provisorio: ${nombre(L0.id)}, con ${cant(gap,'punto')} de margen y ${cant(q,'fecha',0,1)} por jugar.`,`Alcanzar a ${nombre(L0.id)} se hace cuesta arriba: ${nombre(L1.id)}, el más cercano, está a ${cant(gap,'punto')} y ${quedan(q)}.`][turnoDe(5,'esc',f)]);")
rep("else if(cerca.length===1)s.push(gap?`${nombre(L1.id)}, a ${cant(gap,'punto')}, es el único que le sigue el ritmo a ${nombre(L0.id)}; ${quedan(q)}.`","else if(cerca.length===1)s.push(gap?[`${nombre(L1.id)}, a ${cant(gap,'punto')}, es el único que le sigue el ritmo a ${nombre(L0.id)}; ${quedan(q)}.`,`El título es cosa de dos: ${nombre(L0.id)} y ${nombre(L1.id)}, separados por ${cant(gap,'punto')}, y ${quedan(q)}.`,`Con ${cant(q,'fecha',0,1)} por delante, solo ${nombre(L1.id)} aguanta el paso de ${nombre(L0.id)}: está a ${cant(gap,'punto')}.`][turnoDe(3,'dos',f)]")
rep("    else s.push(`Hay ${cant(cerca.length+1,'equipo')} separados por ${cant(N,'punto')} o menos en la parte de arriba y ${quedan(q)}: el campeonato está para cualquiera.`);","    else s.push([`Hay ${cant(cerca.length+1,'equipo')} separados por ${cant(N,'punto')} o menos en la parte de arriba y ${quedan(q)}: el campeonato está para cualquiera.`,`Nadie se despega: ${cant(cerca.length+1,'equipo')} entran en ${cant(N,'punto')} y ${quedan(q)}.`,`${nombre(L0.id)} manda, pero con ${cant(cerca.length,'equipo')} respirándole en la nuca. ${Mayus(quedan(q))}.`,`Campeonato parejo como pocos: ${cant(cerca.length+1,'equipo')} pelean arriba en un pañuelo de ${cant(N,'punto')}.`][turnoDe(4,'par',f)]);")
rep("el mismo que dio la vuelta el año pasado.`][f%3]);","el mismo que dio la vuelta el año pasado.`][turnoDe(3,'def',f)]);")
# zonas y playoffs: la gente del partido más fuerte de la fecha
rep("  return out.sort((a,b)=>b.peso-a.peso).slice(0,6);\n}\nfunction columnaTemporada","""  if(!V.pasada&&!out.some(x=>x.tipo==='gente')){const j=V.ronda.filter(m=>m[2]!=null);if(j.length){const m=j[(ptOrd+f)%j.length],w=(ptOrd+f)%2?m[0]:m[1],r=deEquipo(w,[m]),g=itemGente(r.gf>r.gc?'gano':r.gf<r.gc?'perdio':'empato',w,f,{r},'',40);if(g)out.push(g);}}
  return out.sort((a,b)=>b.peso-a.peso).slice(0,6);
}
function columnaTemporada""")
# cierre
rep("titulo:`La sorpresa: ${nombre(sor[0])}`,texto:`Terminó ${sor[2]}.º, muy por encima de lo que se esperaba de su plantel.`","titulo:vari('sor',h.year,[`La sorpresa: ${nombre(sor[0])}`,`El gran año de ${nombre(sor[0])}`,`${nombre(sor[0])} rompió los pronósticos`]),texto:vari('sorT',h.year,[`Terminó ${sor[2]}.º, muy por encima de lo que se esperaba de su plantel.`,`Por plantel no estaba entre los primeros, y acabó ${sor[2]}.º.`,`Quedó ${sor[2]}.º, ${cant(sor[1],'puesto')} más arriba de lo que decía su nivel.`])")
rep("titulo:`El año para olvidar de ${nombre(dec[0])}`,texto:`Uno de los candidatos y terminó ${dec[2]}.º.`","titulo:vari('dec',h.year,[`El año para olvidar de ${nombre(dec[0])}`,`La decepción: ${nombre(dec[0])}`,`¿Qué le pasó a ${nombre(dec[0])}?`]),texto:vari('decT',h.year,[`Uno de los candidatos y terminó ${dec[2]}.º.`,`Arrancó entre los favoritos y acabó ${dec[2]}.º.`,`Tenía plantel para pelear arriba y quedó ${dec[2]}.º.`])")
i=s.index("  const fy=1000+h.year;");j=s.index("  const rv=h.rec&&h.rec[id],bg=",i)
s=s[:i]+"""  const fy=h.year,cs=[...new Set((l.camp&&l.camp.length?l.camp.map(x=>x[1]):[c]))],sb=tb.find(r=>!cs.includes(r[0])),voz=[];
  const dice=(tp,eq,d,peso)=>{const g=itemGente(tp,eq,fy,d,'',peso);if(g)voz.push(g);};
  dice('campeon',cs[0],{},85);
  const asc=l.asc||[];if(asc.length)dice('subio',asc[(ptOrd+fy)%asc.length],{},72);
  if(l.desc&&l.desc[0])dice('bajo',l.desc[(ptOrd+fy)%l.desc.length],{},50);
  if(sor&&!cs.includes(sor[0])&&!asc.includes(sor[0]))dice('sorpresa',sor[0],{pos:sor[2]},48);
  if(sb&&!asc.includes(sb[0])&&(!sor||sor[0]!==sb[0]))dice('sub',sb[0],{dif:Math.max(0,pts-sb[1])},46);
  out.push(...voz.slice(0,3));
"""+s[j:]
rep("titulo:`${nombre(c)}, campeón ${h.year}`,texto:`Ganó ${artLiga(l.name)} ${l.name}${l.p","titulo:vari('camp',h.year,[`${nombre(c)}, campeón ${h.year}`,`El ${h.year} fue de ${nombre(c)}`,`${nombre(c)} dio la vuelta`,`${nombre(c)} se quedó con el título`]),texto:`Ganó ${artLiga(l.name)} ${l.name}${l.p")
open(f,'w').write(s)
