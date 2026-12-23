f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("if(e.loc!=null)t.loc=+e.loc;\n","if(e.loc!=null)t.loc=+e.loc;if(e.info&&typeof e.info==='object')t.info=clone(e.info);\n")
rep("if(t.loc!=null)e.loc=t.loc;return e;","if(t.loc!=null)e.loc=t.loc;if(t.info)e.info=clone(t.info);return e;")
rep("h2h:{}};\n  const cf","h2h:{}};\n  if(pk.campeones&&typeof pk.campeones==='object')st.campeones=clone(pk.campeones);\n  const cf")
rep("clasicos:(S.clasicos||[]).filter(([a,b])=>S.teams[a]&&S.teams[b])};\n}","clasicos:(S.clasicos||[]).filter(([a,b])=>S.teams[a]&&S.teams[b]),...(S.campeones?{campeones:clone(S.campeones)}:{})};\n}")
rep("/* elegir paquete: lo primero","""/* ficha del club */
.fc-cab{display:flex;gap:16px;align-items:center;margin-bottom:14px}
.fc-cab .fc-esc{flex:none;width:76px;height:84px;display:grid;place-items:center}
.fc-cab .dot{width:52px;height:62px;border-radius:5px 5px 24px 24px;box-shadow:0 0 0 3px #fff}
.fc-cab .dot.esc{width:76px;height:84px;margin:0;box-shadow:none}
.fc-cab h1{margin:0;font-size:30px;line-height:1}.fc-cab p{margin:4px 0 0;font-size:13px;line-height:1.4;color:var(--texto2)}
.fc-cab .cerrar{margin-left:auto;align-self:flex-start;flex:none}
.fc-dat{margin:0 0 4px;font-size:14px;line-height:1.55}.fc-dat div{display:flex;gap:10px}.fc-dat dt{flex:none;width:112px;color:var(--texto2)}.fc-dat dd{margin:0}
.fc-tit{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:14px 16px;margin:0;padding:0;list-style:none}
.fc-tit b{display:block;font:800 36px/1 var(--tit);color:var(--campeon);font-variant-numeric:tabular-nums}
.fc-tit span{display:block;font-size:13px;line-height:1.25}.fc-tit small{display:block;font-size:12px;color:var(--lima)}
.fc-ed{margin-top:var(--s5);border-top:1px solid var(--linea)}
.fc-ed summary{min-height:48px;display:flex;align-items:center;cursor:pointer;font:700 18px/1 var(--tit)}
/* elegir paquete: lo primero""")
a=s.index("function pEquipo(id){");b=s.index("  h+=rachaEquipo(id);\n  const ks=Object.keys(T);")
s=s[:a]+"""// títulos de toda la historia: los que trae el paquete más los ganados en esta partida
const NOM_TIT={libertadores:'Copa Libertadores',sudamericana:'Copa Sudamericana',recopa:'Recopa Sudamericana',intercontinental:'Copa Intercontinental'};
function vitrinaClub(id){
  const t=S.teams[id],I=(t.info&&t.info.tit)||{},T=titulos()[id]||{},l=ligaDe(id),mias={};
  const clave=c=>c.tit||(c.type==='liga'&&c.p===t.p?(c.tier===1?'liga':c.tier===2?'segunda':null):null);
  const nom={...NOM_TIT};
  for(const c of S.comps){const k=clave(c);if(!k||(c.p!==t.p&&c.p!=='INT'))continue;nom[k]=c.name;mias[k]=(mias[k]||0)+((T[c.id]||[]).length);}
  return['liga','copa','libertadores','intercontinental','sudamericana','recopa','segunda'].map(k=>{const v=+I[k]||0,m=mias[k]||0;return v+m?`<li><b>${v+m}</b><span>${esc(nom[k]||(k==='copa'?'Copa nacional':k==='segunda'?'Segunda división':'Primera división'))}</span>${m?`<small>${cant(m,'ganada','ganadas',1)} por vos</small>`:''}</li>`:'';}).join('');
}
function pEquipo(id){
  const t=S.teams[id],l=ligaDe(id),T=titulos()[id]||{},I=t.info||{},mil=n=>String(n).replace(/\\B(?=(\\d{3})+$)/g,'.');
  const donde=[I.ciudad,PAISES[t.p]].filter(Boolean).join(', ');
  let h=`<div class="fc-cab"><div class="fc-esc">${dot(id)}</div><div><h1>${esc(t.n)}</h1><p>${esc(donde)}<br>${l?esc(l.name):'Sin liga'}, nivel <b class="n">${lv(id)}</b></p></div><button class="cerrar" data-act="cerrar" aria-label="Cerrar">×</button></div>`;
  const dat=[['Fundado',I.fund?'en '+I.fund:''],['Le dicen',I.apodo?esc(I.apodo):''],['Estadio',I.estadio?esc(I.estadio)+(I.cap?`, para ${mil(I.cap)} personas`:''):''],['Goleador histórico',I.gol?`${esc(I.gol[0])}${I.gol[1]?`, ${mil(I.gol[1])} goles`:''}`:'']].filter(x=>x[1]);
  if(dat.length)h+=`<dl class="fc-dat">${dat.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`;
  const vit=vitrinaClub(id);if(vit)h+=`<h2>Vitrina</h2><ul class="fc-tit">${vit}</ul>`;
  h+=lineaClasico(id);
"""+s[b:]
rep("  h+=`<h2>Títulos</h2>${ks.length?","  h+=`<h2>Títulos en tu partida</h2>${ks.length?")
rep(""":'<p class="nota">Aparece cuando termine la primera temporada.</p>'}`;
  return h;
}""",""":'<p class="nota">Aparece cuando termine la primera temporada.</p>'}`;
  const[c1,c2]=colores(t);const hex=c=>c.startsWith('#')?c:'#888888';
  h+=`<details class="fc-ed"${ui.fcEd?' open':''}><summary data-act="fcEd">Cambiar nivel, nombre o colores</summary>`;
  h+=`<label class="campo"><span>Nivel: <b class="n" id="nivTxt">${lv(id)}</b> de 100</span><input type="range" min="0" max="100" value="${lv(id)}" data-ch="tNivel" data-id="${id}"></label>`;
  h+=`<label class="campo"><span>Nombre</span><input type="text" value="${esc(t.n)}" data-ch="tNombre" data-id="${id}"></label>`;
  h+=`<div class="fila"><label class="campo"><span>Color 1</span><input type="color" value="${hex(c1)}" data-ch="tC1" data-id="${id}"></label><label class="campo"><span>Color 2</span><input type="color" value="${hex(c2)}" data-ch="tC2" data-id="${id}"></label><label class="campo"><span>País</span><select data-ch="tPais" data-id="${id}">${ORDEN.filter(p=>p!=='INT').map(p=>`<option value="${p}" ${p===t.p?'selected':''}>${PAISES[p]}</option>`).join('')}</select></label></div></details>`;
  return h;
}""")
rep("    case'cambiarPack':","    case'fcEd':ui.fcEd=!ui.fcEd;return;\n    case'cambiarPack':")
rep("Tocá un equipo para cambiarle el nivel, el nombre o los colores.","Tocá un equipo para ver su historia o cambiarle el nivel, el nombre y los colores.")
open(f,'w').write(s)
