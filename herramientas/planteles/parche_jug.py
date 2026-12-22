import subprocess
R='/home/claude/master-futbol/'
f=R+'index.html';s=subprocess.run(['git','-C',R,'show','main:index.html'],capture_output=True,text=True).stdout
m=open('/home/claude/scripts/jugadores.js').read();val=open('/home/claude/scripts/valor.js').read()
nac='AFG Afganistán,ALB Albania,ALG Argelia,AND Andorra,ANG Angola,ARG Argentina,ARM Armenia,AUS Australia,AUT Austria,AZE Azerbaiyán,BAN Bangladés,BEL Bélgica,BEN Benín,BFA Burkina Faso,BHR Baréin,BIH Bosnia y Herzegovina,BLR Bielorrusia,BOL Bolivia,BRA Brasil,BUL Bulgaria,BDI Burundi,CAM Camboya,CAN Canadá,CGO Congo,CHA Chad,CHI Chile,CHN China,CIV Costa de Marfil,CMR Camerún,COD RD del Congo,COL Colombia,COM Comoras,CPV Cabo Verde,CRC Costa Rica,CRO Croacia,CTA República Centroafricana,CUB Cuba,CUW Curazao,CYP Chipre,CZE República Checa,DEN Dinamarca,DOM República Dominicana,ECU Ecuador,EGY Egipto,ENG Inglaterra,EQG Guinea Ecuatorial,ERI Eritrea,ESP España,EST Estonia,ETH Etiopía,FIN Finlandia,FRA Francia,FRO Islas Feroe,GAB Gabón,GAM Gambia,GEO Georgia,GER Alemania,GHA Ghana,GNB Guinea-Bisáu,GRE Grecia,GUA Guatemala,GUI Guinea,GUY Guyana,HAI Haití,HKG Hong Kong,HON Honduras,HUN Hungría,IDN Indonesia,IND India,IRL Irlanda,IRN Irán,IRQ Irak,ISL Islandia,ISR Israel,ITA Italia,JAM Jamaica,JOR Jordania,JPN Japón,KAZ Kazajistán,KEN Kenia,KGZ Kirguistán,KOR Corea del Sur,KOS Kosovo,KSA Arabia Saudita,KUW Kuwait,LBN Líbano,LBR Liberia,LBY Libia,LTU Lituania,LUX Luxemburgo,LVA Letonia,MAD Madagascar,MAR Marruecos,MAS Malasia,MDA Moldavia,MEX México,MKD Macedonia del Norte,MLI Malí,MLT Malta,MNE Montenegro,MOZ Mozambique,MTN Mauritania,NAM Namibia,NCA Nicaragua,NED Países Bajos,NGA Nigeria,NIG Níger,NIR Irlanda del Norte,NOR Noruega,NZL Nueva Zelanda,OMA Omán,PAN Panamá,PAR Paraguay,PER Perú,PHI Filipinas,PLE Palestina,POL Polonia,POR Portugal,PUR Puerto Rico,QAT Catar,ROU Rumania,RSA Sudáfrica,RUS Rusia,RWA Ruanda,SCO Escocia,SDN Sudán,SEN Senegal,SLE Sierra Leona,SLV El Salvador,SRB Serbia,SUI Suiza,SUR Surinam,SVK Eslovaquia,SVN Eslovenia,SWE Suecia,SYR Siria,TAN Tanzania,THA Tailandia,TJK Tayikistán,TOG Togo,TPE Taiwán,TRI Trinidad y Tobago,TUN Túnez,TUR Turquía,UAE Emiratos Árabes Unidos,UGA Uganda,UKR Ucrania,URU Uruguay,USA Estados Unidos,UZB Uzbekistán,VEN Venezuela,VIE Vietnam,WAL Gales,ZAM Zambia,ZIM Zimbabue'
m=m.replace('//VALOR\n',val.strip()+'\n').replace("const pais=","const pais=")
m=m.replace("pais=PAISES[j[3]]||'';","pais=NACION[j[3]]||PAISES[j[3]]||'';").replace("const edadJ=","const NACION=Object.fromEntries('"+nac+"'.split(',').map(x=>[x.slice(0,3),x.slice(4)]));\nconst edadJ=")
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
rep("// goles de un partido de esta temporada:",m+"// goles de un partido de esta temporada:")
rep("function plantel(tid,year){\n","function plantel(tid,year){\n  if(S.jug&&S.jug[tid]&&S.jug[tid].length)return plantelGol(tid);\n")
rep("return{t,j:+j,n,nom:plantel(t,S.se.year)[+j].n};})","const x=plantel(t,S.se.year)[+j];return{t,j:+j,i:x.j,n,nom:x.n};})")
# carga del paquete
rep("    st.teams[t.id]=t;\n  }\n","    st.teams[t.id]=t;if(Array.isArray(e.pl)&&e.pl.length)(st.jug=st.jug||{})[t.id]=e.pl.map(j=>j.slice());\n  }\n  if(!pk.sinPlanteles)armarPlanteles(st);\n")
rep("if(t.info)e.info=clone(t.info);return e;});","if(t.info)e.info=clone(t.info);if(S.jug&&S.jug[t.id])e.pl=S.jug[t.id].map(j=>j.slice(0,10));return e;});")
rep("if(gid)S.gid=gid;armarTemporada();","if(gid)S.gid=gid;PLANT.clear();armarTemporada();")
# fin de temporada y mercado
rep("  anotarTemporada(h);\n","  anotarTemporada(h);anotarJugadores();if(S.jug)S.lvAntes=Object.fromEntries(Object.values(S.teams).map(t=>[t.id,Math.round(t.lv)]));\n")
rep("S.hist.push(h);evolucionar(h);se.fin=true;","S.hist.push(h);const lv0=S.jug&&Object.values(S.teams).map(t=>[t,t.lv]);evolucionar(h);if(lv0)for(const[t,v]of lv0){t.ob=t.lv;t.lv=v;}se.fin=true;")
rep("const t=S.teams[id];t.lv=t.base=num(v,0,100);guardar();break;","const t=S.teams[id],nv=num(v,0,100);if(S.jug&&S.jug[id])moverPlantel(id,nv-t.lv);else t.lv=nv;t.base=nv;guardar();break;")
rep("function nuevaTemporada(){S.year++;podarCruces();","function nuevaTemporada(){S.year++;podarCruces();if(S.jug){mercadoJugadores(S.lvAntes);delete S.lvAntes;}")
# guardar: los planteles cambian una vez por año, así que su texto se arma una sola vez
rep("function partidaTxt(){const H=S.hist.map(histTxt),{hist,...r}=S,t=JSON.stringify(r);return t.slice(0,-1)+(t.length>2?',':'')+'\"hist\":['+H.join(',')+']}';}",
"let JTXT=null,JDE=null;\nfunction jugTxt(){const k=S.jug&&S.year+'|'+(S.se&&S.se.fin)+'|'+(S.jugN||0);if(JDE===S.jug&&JTXT&&JTXT.k===k)return JTXT.t;JDE=S.jug;JTXT={k,t:JSON.stringify(S.jug)};return JTXT.t;}\nfunction partidaTxt(){const H=S.hist.map(histTxt),{hist,jug,...r}=S,t=JSON.stringify(r);return t.slice(0,-1)+(t.length>2?',':'')+(jug?'\"jug\":'+jugTxt()+',':'')+'\"hist\":['+H.join(',')+']}';}")
# goleadores que se tocan
rep("""<td><button class="eq" data-act="equipo" data-id="${x.t}">${dot(x.t)}<span>${esc(x.nom)}</span></button></td>""","""<td><button class="eq" ${x.i!=null?`data-act="jugador" data-i="${x.i}"`:'data-act="equipo"'} data-id="${x.t}">${dot(x.t)}<span>${esc(x.nom)}</span></button></td>""")
# libro de pases
rep("const se=S.se;if(se.fin)return vResumen();","const se=S.se;if(se.fin)return vResumen();if(ui.libro&&S.pases)return vPases();")
rep("+tuHistoria()+simVarias();","+tuHistoria()+(S.pases?`<button class=\"btn\" style=\"margin:0 0 var(--s4)\" data-act=\"libro\">Libro de pases ${S.pases.y}</button>`:'')+simVarias();")
rep("  const acc=ui.ocupado?","  const acc=ui.libro&&S.pases&&!se.fin&&ui.tab==='temporada'?`<button class=\"btn prim\" data-act=\"libroFin\">${se.fecha?'Volver a la temporada':'Empezar la '+se.year}</button>`:ui.ocupado?")
rep("    case'nueva':nuevaTemporada();ui.tab='temporada';guardar();break;","    case'nueva':nuevaTemporada();ui.tab='temporada';ui.libro=!!S.pases;ui.lpP=S.miPais;ui.lpMas=false;scrollTo(0,0);guardar();break;\n    case'libro':ui.libro=true;ui.lpP=S.miPais;ui.lpMas=false;scrollTo(0,0);break;\n    case'libroFin':ui.libro=false;scrollTo(0,0);break;\n    case'lpPais':ui.lpP=v;ui.lpMas=false;break;\n    case'lpMas':ui.lpMas=true;break;\n    case'jugador':ui.panel={t:'jugador',id,i:+b.dataset.i};ui.conf=null;$('#panel').scrollTop=0;break;\n    case'alPlantel':ui.fcTab='plantel';return abrir('equipo',id);\n    case'fcTab':ui.fcTab=v;$('#panel').scrollTop=0;break;")
rep("    case'equipo':return abrir('equipo',id);","    case'equipo':ui.fcTab='club';return abrir('equipo',id);")
# ficha del club con pestañas
rep("p.innerHTML=P.t==='equipo'?pEquipo(P.id):","p.innerHTML=P.t==='jugador'?pJugador(P.id,P.i):P.t==='equipo'?pEquipo(P.id):")
rep("if(!P||(P.t==='equipo'&&!S.teams[P.id])","if(!P||((P.t==='equipo'||P.t==='jugador')&&!S.teams[P.id])")
i=s.index("  const dat=[['Fundado'");
s=s[:i]+"""  const conJ=S.jug&&S.jug[id],tb=conJ?ui.fcTab||'club':'todo';
  if(conJ)h+=`<nav class="fc-tabs" aria-label="Ficha">${[['club','El club'],['plantel','Plantel'],['temporadas','Temporadas']].map(([k,n])=>`<button data-act="fcTab" data-v="${k}" aria-current="${tb===k}">${n}</button>`).join('')}</nav>`;
  if(tb==='plantel')return h+vPlantel(id);
  if(tb!=='temporadas'){
"""+s[i:]
rep("  h+=rachaEquipo(id);\n  const ks=Object.keys(T);\n","  h+=rachaEquipo(id);\n  }\n  if(tb!=='club'){\n  const ks=Object.keys(T);\n")
rep("  const[c1,c2]=colores(t);const hex=c=>c.startsWith('#')?c:'#888888';\n  h+=`<details class=\"fc-ed\"","  }\n  if(tb==='temporadas')return h;\n  const[c1,c2]=colores(t);const hex=c=>c.startsWith('#')?c:'#888888';\n  h+=`<details class=\"fc-ed\"")
# elegir: con jugadores o solo clubes
rep("<h2>¿De qué país es tu partida?</h2><p>","<div class=\"el-cab\"><h2>¿De qué país es tu partida?</h2><span class=\"pack\">Paquete: ${esc(pk.nombre||'Sin nombre')}<button data-act=\"cambiarPack\">Cambiar</button></span></div><p>")
i=s.index("<footer><span class=\"pack\">Paquete:");j=s.index("<button class=\"btn prim\" data-act=\"miPais\"",i)
s=s[:i]+"<footer>${S.jug?`<div class=\"seg\" role=\"group\" aria-label=\"Con jugadores o solo clubes\"><button data-act=\"conJug\" data-v=\"si\" aria-pressed=\"${!ui.soloClubes}\">Con jugadores</button><button data-act=\"conJug\" data-v=\"no\" aria-pressed=\"${!!ui.soloClubes}\">Solo clubes</button></div><small class=\"el-q\">${ui.soloClubes?'Cada club tiene su nivel y listo.<br>Más liviano.':'Planteles, goleadores y pases.<br>El nivel sale del plantel.'}</small>`:''}"+s[j:]
rep("    case'miPais':S.miPais=v;","    case'conJug':ui.soloClubes=v==='no';break;\n    case'miPais':if(ui.soloClubes&&S.jug){delete S.jug;for(const t of Object.values(S.teams))t.lv=t.base;}S.miPais=v;")
css='''.el-cab{display:flex;align-items:baseline;gap:16px}.el-cab .pack{margin-left:auto;font-size:12px;color:var(--texto2)}.el-cab .pack button{border:0;background:none;color:var(--texto);text-decoration:underline;text-underline-offset:3px;font:600 12px system-ui;padding:12px 0 12px 8px;margin:-12px 0;cursor:pointer}
.elige footer .seg{flex:none;flex-wrap:nowrap}.elige footer .seg button{min-height:44px}.el-q{font-size:12.5px;line-height:1.35;color:var(--texto2);white-space:nowrap}
@media(max-width:700px){.elige footer{flex-wrap:wrap}.elige footer .btn.prim{flex:1 1 100%}}
/* planteles, ficha del jugador y libro de pases */
.cam{display:block;flex:none}.cam text{font:800 23px var(--tit)}
.fc-tabs{display:flex;gap:4px;border-bottom:1px solid var(--linea);margin:0 0 10px}.fc-tabs button{min-height:44px;padding:0 12px;border:0;background:none;cursor:pointer;font:700 17px/1 var(--tit);color:var(--texto2);border-bottom:3px solid transparent;margin-bottom:-1px}.fc-tabs button[aria-current=true]{color:var(--texto);border-color:var(--lima)}
.jf{display:grid;grid-template-columns:30px minmax(0,1fr) 34px 44px 86px;align-items:center;gap:6px;width:100%;min-height:44px;padding:0;border:0;border-top:1px solid var(--linea);background:none;color:var(--texto);font:14px/1.3 system-ui,sans-serif;text-align:left;cursor:pointer}button.jf:hover{background:var(--panel2)}
.jf.enc{border:0;min-height:30px;font-size:12px;color:var(--texto2);cursor:default}.jf .r,.jf .nv{text-align:right;font-variant-numeric:tabular-nums}.jf .d{font:800 17px/1 var(--tit);color:var(--texto2);text-align:center}.jf .nv{font:800 20px/1 var(--tit)}.jf.enc .nv{font:inherit}.jf .e{color:var(--texto2)}.jf>.r:last-child{font-size:13px}.jf.enc>.r:last-child{font-size:12px}
.no{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.jf-t{margin:14px 0 4px;font:700 16px/1 var(--tit);color:var(--texto2)}
.jg{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:16px;align-items:center}.jg h1{margin:0;font:800 28px/1 var(--tit)}.jg p{margin:5px 0 0;font-size:13px;line-height:1.4;color:var(--texto2)}.jg .cerrar{align-self:start}
.jd{display:flex;justify-content:space-between;gap:12px;margin:16px 0 14px}.jd b{display:block;font:800 26px/1 var(--tit);white-space:nowrap}.jd span{display:block;margin-top:3px;font-size:12px;color:var(--texto2)}
.tt{width:100%;border-collapse:collapse;font-size:13.5px}.tt th{font-weight:400;font-size:12px;color:var(--texto2);text-align:left;padding:4px 0}.tt td{border-top:1px solid var(--linea);height:38px;padding:0}.tt .r{text-align:right;width:46px}.tt td.r{font:700 17px/1 var(--tit);font-variant-numeric:tabular-nums}.tt .cl{display:flex;align-items:center;gap:8px}
.jg-v{display:inline-flex;align-items:center;gap:8px;margin-top:16px}
.lp-cab h1{margin:0}.lp-cab .sub{margin:2px 0 12px}.p3{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(0,1fr);gap:14px;align-items:start}.pp{background:var(--panel);border-radius:14px;padding:12px 16px 6px}.pp h2{margin:0 0 8px;font:700 17px/1 var(--tit)}
.ps{display:grid;grid-template-columns:minmax(0,1fr) 44px 20px 44px 92px;align-items:center;gap:4px;min-height:46px;border-top:1px solid var(--linea);font-size:14px}.ps b{font-weight:600}.ps small{display:block;font-size:12px;line-height:1.2;color:var(--texto2)}.ps button{min-height:44px;border:0;background:none;cursor:pointer;display:grid;place-items:center}.ps .dot{margin:0;width:26px;height:30px}.ps .fl{color:var(--texto2);display:flex}.ps .num,.cq .num{font:800 19px/1 var(--tit);text-align:right;font-variant-numeric:tabular-nums}
.cq{display:grid;grid-template-columns:28px minmax(0,1fr) auto;gap:10px;align-items:center;width:100%;min-height:44px;padding:0;border:0;border-top:1px solid var(--linea);background:none;color:var(--texto);font:14px system-ui,sans-serif;text-align:left;cursor:pointer}.cq .dot{margin:0}.sb{color:var(--sube)}.bj{color:var(--baja)}.lp-mas{width:100%;margin:8px 0}
@media(max-width:700px){.p3{grid-template-columns:1fr}}
'''
rep("/* el inicio y la bienvenida quedan fijos:",css+"/* el inicio y la bienvenida quedan fijos:")
rep("['Goleador',I.gol?","['Plantel',conJ?plata(S.jug[id].reduce((s,j)=>s+valorJ(j,id),0))+', '+S.jug[id].length+' jugadores':''],['Goleador',I.gol?")
open(f,'w').write(s);print('ok')
