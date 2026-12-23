f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# partidas guardadas con la primera versión de las etapas
rep("  if(!s.h2h)s.h2h={};\n","  if(!s.h2h)s.h2h={};\n  for(const L of Object.values(s.se&&s.se.ligas||{}))for(const e of L.etapas||[])if(e.cup)e.cup.ko.forEach((ro,r)=>{if(ro.n!=null)return;ro.n=ro.iv?2:1;ro.fin=r===e.cup.plan.R-1;let k=0;ro.ties.forEach(t=>{if(!t.bye){t.ix=ro.iv?[k,k]:[k];k++;}});});\n")
# ---------- modelos ----------
i=s.index("const MODELOS=[");j=s.index("function ponerModelo(l,k){")
s=s[:i]+r"""const p2=n=>1<<Math.ceil(Math.log2(Math.max(2,n)));
const E1=(e,a,b,m)=>({e,desde:a||1,hasta:b||a||1,...(m?{mejores:m}:{})});
// [id, nombre, explicación, armador(cantidad de clubes) → {etapas, campeon} o null si es una liga común, mínimo de clubes]
const MODELOS=[
['iv','Liga, ida y vuelta','Todos contra todos, dos ruedas',()=>null,2],
['i','Liga, solo ida','Todos contra todos, una rueda',()=>null,2],
['elim','Eliminación directa','El que pierde queda afuera, hasta la final',n=>({campeon:'fin',etapas:[{id:'fin',n:'Eliminatoria',tipo:'llave'}]}),2],
['grupos','Grupos y eliminatoria','Como un Mundial: grupos, y los mejores siguen en cruces hasta la final',n=>{const g=Math.max(2,Math.min(16,Math.round(n/4))),q=g*2,f=p2(q)-q,chico=Math.floor(n/g);const en=[E1('gru',1,2)];if(f&&f<=g&&chico>=3)en.push(E1('gru',3,3,f));return{campeon:'fin',etapas:[{id:'gru',n:'Fase de grupos',tipo:'todos',vueltas:1,zonas:g},{id:'fin',n:'Eliminatoria',tipo:'llave',tercero:true,entran:en}]};},6],
['playoffs','Liga y playoffs','Una fase regular y los mejores definen el título en cruces',n=>({campeon:'fin',etapas:[{id:'reg',n:'Fase regular',tipo:'todos',vueltas:2},{id:'fin',n:'Playoffs',tipo:'llave',iv:true,entran:[E1('reg',1,n>=12?8:n>=6?4:2)]}]}),4],
['suiza','Fase liga y cruces','Una tabla única donde nadie juega contra todos. Los de arriba pasan directo y el resto va a un repechaje',n=>{const o=Math.max(2,p2(n/4+.01)/(p2(n/4+.01)>n/3?2:1)),k=Math.min(n%2?n:n-1,8);return{campeon:'fin',etapas:[{id:'lig',n:'Fase liga',tipo:'todos',partidos:k},{id:'rep',n:'Repechaje',tipo:'llave',iv:true,finalIV:true,rondas:1,entran:[E1('lig',o+1,o*3)]},{id:'fin',n:'Eliminatoria',tipo:'llave',iv:true,entran:[E1('lig',1,o),E1('rep',1,o)]}]};},8],
['dos','Dos torneos y final','Apertura y Clausura. Los ganadores juegan una semifinal, y el que pasa va contra el primero de la tabla anual',n=>({campeon:'final',etapas:[{id:'ap',n:'Apertura',tipo:'todos',vueltas:1},{id:'cl',n:'Clausura',tipo:'todos',vueltas:1},{id:'semi',n:'Semifinal',tipo:'llave',entran:[E1('ap'),E1('cl')]},{id:'final',n:'Final',tipo:'llave',finalIV:true,directo:['ap','cl'],entran:[E1('semi'),E1('anual')]}]}),4],
['zonas','Zonas y playoffs','Dos torneos con zonas, y playoffs para definir cada uno',n=>{const k=n>=28?8:n>=14?4:2;return{campeon:'titulos',etapas:[['ap','Apertura'],['cl','Clausura']].flatMap(([i,nm])=>[{id:i,n:nm,tipo:'todos',vueltas:1,zonas:2,cruza:true,extra:n%4===2?1:0},{id:i+'p',n:`Playoffs del ${nm}`,tipo:'llave',titulo:'Torneo '+nm,entran:[E1(i,1,k)]}])};},6],
['cuad','Cuadrangulares y final','Los 8 mejores van a dos grupos y los ganadores juegan la final',n=>({campeon:'fin',etapas:[{id:'reg',n:'Fase regular',tipo:'todos',vueltas:2},{id:'cua',n:'Cuadrangulares',tipo:'todos',vueltas:2,zonas:2,reparto:'orden',suma:false,entran:[E1('reg',1,8)]},{id:'fin',n:'Final',tipo:'llave',finalIV:true,entran:[E1('cua')]}]}),10],
['liguilla','Tabla partida','A mitad de camino la tabla se divide: arriba juegan por el título y abajo por no descender, con los puntos que traían',n=>{const a=Math.max(2,Math.round(n/2));return{campeon:'anual',etapas:[{id:'reg',n:'Fase inicial',tipo:'todos',vueltas:2},{id:'lig',n:'Fase final',tipo:'todos',vueltas:1,puestos:[[1,a],[a+1,n]],nombres:['Por el título','Por no descender']}]};},6]];
"""+s[j:]
rep("const m=MODELOS.find(x=>x[0]===k),r=m[3](l.teams.length);","const m=MODELOS.find(x=>x[0]===k)||MODELOS[0],r=m[3](l.teams.length);")
# textos del editor
rep("e.zonas>1?`${e.zonas} grupos, ${e.vueltas===2?'ida y vuelta':'solo ida'}`:`Todos contra todos, ${e.vueltas===2?'ida y vuelta':'solo ida'}`;","`${e.zonas>1?`${e.zonas} grupos`:e.partidos?'Una sola tabla':'Todos contra todos'}, ${e.partidos?`${e.partidos} partidos cada uno`:RUEDAS[(e.vueltas||1)-1]}`;")
rep("function detalleEtapa(e,l){","const RUEDAS=['solo ida','ida y vuelta','tres ruedas','cuatro ruedas'];\nfunction detalleEtapa(e,l){")
rep("return o&&o.tipo==='llave'?`el ganador de ${o.n}`:a===b?","if(x.mejores)return`los ${x.mejores} mejores ${a===b?`${a}.º`:`del ${a}.º al ${b}.º`} de cada zona`;if(o&&o.tipo==='llave')return a===1&&b===1?`el ganador de ${o.n}`:a===1&&o.rondas?`los ${b} que pasan de ${o.n}`:a===b&&a===2?`el que pierde ${o.n}`:`del ${a}.º al ${b}.º de ${o.n}`;return a===b?")
rep("if(!e.entran||!e.entran.length)return'La juegan todos.';","if((!e.entran||!e.entran.length)&&!e.total)return'La juegan todos.';\n  if(!e.entran||!e.entran.length)return`Entran los ${e.total} primeros de la tabla anual.`;")
rep("""segm('emV',[['1','Solo ida'],['2','Ida y vuelta']],e.vueltas===2?'2':'1',`data-i="${i}"`)}</div>`;""","""segm('emV',[['1','Una'],['2','Dos'],['3','Tres'],['4','Cuatro']],String(e.vueltas||1),`data-i="${i}"`)}</div>`;
      if(e.puestos)c+=`<div class="campo"><span>Los puntos que traían</span>${segm('emAr',[['todo','Valen enteros'],['mitad','La mitad'],['nada','Empiezan de cero']],e.arrastra||'todo',`data-i="${i}"`)}</div>`;
      if(e.tipo==='todos'&&!e.puestos)c+=`<label class="campo"><span>Partidos de cada uno (0 = contra todos)</span><input type="number" min="0" max="60" value="${e.partidos||0}" data-ch="emPj" data-i="${i}"></label>`;""")
rep("""${segm('emIV',[['no','Partido único'],['si','Ida y vuelta']],e.iv?'si':'no',`data-i="${i}"`)}</div><div class="campo"><span>Final</span>${segm('emF',[['no','Única, en cancha neutral'],['si','Ida y vuelta']],e.finalIV?'si':'no',`data-i="${i}"`)}</div>`;""","""${serieSel('emIV',e.mejor||(e.iv?2:1),i)}</div><div class="campo"><span>Final</span>${serieSel('emF',e.mejorF||(e.finalIV?2:1),i)}</div>
<div class="campo"><span>Se cruzan</span>${segm('emCz',[['posicion','El mejor con el peor'],['sorteo','Por sorteo']],e.cruces||'posicion',`data-i="${i}"`)}</div>
<div class="campo"><span>Si empatan en la ida y vuelta</span>${segm('emGv',[['no','Penales'],['si','Gol de visitante, después penales']],e.golVis?'si':'no',`data-i="${i}"`)}</div>
<div class="campo"><span>Partido por el tercer puesto</span>${segm('em3',[['no','No'],['si','Sí']],e.tercero?'si':'no',`data-i="${i}"`)}</div>
<div class="campo"><span>Se juega</span>${segm('emRo',[['0','Hasta que gane uno'],['1','Una ronda'],['2','Dos rondas']],String(e.rondas||0),`data-i="${i}"`)}</div>`;""")
rep("function editorEtapas(l){","const serieSel=(act,v,i)=>segm(act,[['1','Un partido'],['2','Ida y vuelta'],['3','Al mejor de 3'],['5','De 5'],['7','De 7']],String(v),`data-i=\"${i}\"`);\nfunction editorEtapas(l,sinModelos){")
rep("""${o&&o.tipo==='llave'?'El ganador':`Del <input type="number" min="1" max="${n}" value="${x.desde||1}" data-ch="emEA" data-i="${i}" data-k="${k}" aria-label="Desde"> al <input type="number" min="1" max="${n}" value="${x.hasta||x.desde||1}" data-ch="emEB" data-i="${i}" data-k="${k}" aria-label="Hasta">`} de""","""Del <input type="number" min="1" max="${n}" value="${x.desde||1}" data-ch="emEA" data-i="${i}" data-k="${k}" aria-label="Desde"> al <input type="number" min="1" max="${n}" value="${x.hasta||x.desde||1}" data-ch="emEB" data-i="${i}" data-k="${k}" aria-label="Hasta"> de""")
rep("""aria-label="Quitar">×</button></div>`;}).join('')||'<p class="nota">Todos los equipos.</p>'}""","""aria-label="Quitar">×</button>${o&&o.zonas>1?`<label style="flex-basis:100%;display:flex;align-items:center;gap:6px">Solo los mejores <input type="number" min="0" max="${n}" value="${x.mejores||0}" data-ch="emEM2" data-i="${i}" data-k="${k}"> (0 = todos)</label>`:o&&o.tipo==='llave'?`<span class="nota" style="flex-basis:100%;margin:0">1 es el que gana, 2 el que pierde la final${o.rondas?'; primero van los que pasaron':''}.</span>`:''}</div>`;}).join('')||'<p class="nota">Todos los equipos.</p>'}""")
rep("""  let h=`<h2>Cómo se juega</h2><div class="em-mod">${MODELOS.map(([k,a,b])=>`<button data-act="emModelo" data-v="${k}" aria-pressed="${k===mod}"><b>${a}</b><span>${b}</span></button>`).join('')}</div>`;""","""  let h=sinModelos?'':`<h2>Cómo se juega</h2><div class="em-mod">${MODELOS.filter(m=>n>=m[4]).map(([k,a,b])=>`<button data-act="emModelo" data-v="${k}" aria-pressed="${k===mod}"><b>${a}</b><span>${b}</span></button>`).join('')}</div>`;""")
rep("    case'emIV':L.etapas[+b.dataset.i].iv=v==='si';cambioDeArmado();break;\n    case'emF':L.etapas[+b.dataset.i].finalIV=v==='si';cambioDeArmado();break;","""    case'emIV':{const e=L.etapas[+b.dataset.i];delete e.mejor;e.iv=v==='2';if(+v>2)e.mejor=+v;cambioDeArmado();break;}
    case'emF':{const e=L.etapas[+b.dataset.i];delete e.mejorF;e.finalIV=v==='2';if(+v>2)e.mejorF=+v;cambioDeArmado();break;}
    case'emAr':L.etapas[+b.dataset.i].arrastra=v;cambioDeArmado();break;
    case'emCz':L.etapas[+b.dataset.i].cruces=v;cambioDeArmado();break;
    case'emGv':L.etapas[+b.dataset.i].golVis=v==='si';cambioDeArmado();break;
    case'em3':L.etapas[+b.dataset.i].tercero=v==='si';cambioDeArmado();break;
    case'emRo':if(+v)L.etapas[+b.dataset.i].rondas=+v;else delete L.etapas[+b.dataset.i].rondas;cambioDeArmado();break;""")
rep("    case'emX':L.etapas[i].extra","    case'emPj':{const q=num(v,0,60);if(q)L.etapas[i].partidos=q;else delete L.etapas[i].partidos;cambioDeArmado();break;}\n    case'emEM2':{const x=L.etapas[i].entran[+el.dataset.k],q=num(v,0,64);if(q)x.mejores=q;else delete x.mejores;cambioDeArmado();break;}\n    case'emX':L.etapas[i].extra")
rep("if(q&&q.tipo==='llave')x.desde=x.hasta=1;cambioDeArmado();break;}","if(q&&q.tipo==='llave'){x.desde=x.hasta=1;}if(!q||!(q.zonas>1))delete x.mejores;cambioDeArmado();break;}")
# reglas de la tabla, en el editor
rep("  return h+'</div>';\n}\nfunction pLiga(id){","  return h+'</div>'+reglasTabla(l);\n}\nfunction reglasTabla(l){\n  return`<div class=\"campo\" style=\"margin-top:12px\"><span>Puntos por ganar</span>${segm('emPu',[['3','3'],['2','2'],['1','1']],String(l.puntos?l.puntos[0]:3))}</div><div class=\"campo\"><span>Si terminan iguales en puntos</span>${segm('emDe',[['dg','Diferencia de gol'],['victorias','Más ganados'],['entre','Partidos entre sí']],l.desempate||'dg')}</div>`;\n}\nfunction pLiga(id){")
rep("en el orden que quieras.</p>`;","en el orden que quieras.</p>`+reglasTabla(l);")
rep("    case'emR':","    case'emPu':if(v==='3')delete L.puntos;else L.puntos=[+v,v==='1'?0:1,0];cambioDeArmado();break;\n    case'emDe':if(v==='dg')delete L.desempate;else L.desempate=v;cambioDeArmado();break;\n    case'emR':")
# ---------- CREADOR ----------
rep("/* elegir paquete: lo primero que se ve","""/* crear los torneos propios */
.cr{position:relative;z-index:1;min-height:100vh;min-height:100dvh;padding:14px max(3vw,24px) 24px;display:flex;flex-direction:column;gap:14px}
.cr h1{font:800 clamp(28px,3.8vw,42px)/1 var(--tit);margin:0}
.cr-lista{display:grid;grid-template-columns:clamp(270px,33vw,350px) minmax(0,1fr);gap:clamp(20px,4vw,52px);align-items:start;margin:auto 0}
.cr-izq{display:flex;flex-direction:column;gap:12px}.cr-izq p{margin:0;font-size:14px;line-height:1.45;color:var(--texto2)}
.cr .btn.prim.g{min-height:56px;border-radius:14px;box-shadow:0 5px 0 #8FB22C;font-size:22px;width:100%}
.cr .btn.prim.g:active{box-shadow:0 2px 0 #8FB22C;transform:translateY(3px)}.cr .btn.prim.g:disabled{opacity:1;background:var(--panel2);border-color:var(--panel2);color:var(--texto2);box-shadow:none}
.cr-links{display:flex;gap:18px;flex-wrap:wrap}.cr-links button{min-height:44px;border:0;background:none;color:var(--texto2);font-size:13px;cursor:pointer;text-decoration:underline;text-underline-offset:3px;padding:0}
.cr-tor{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.cr-t{display:grid;grid-template-columns:104px minmax(0,1fr) auto;gap:14px;align-items:center;background:rgba(23,37,72,.95);border-radius:14px;padding:8px 8px 8px 12px}
.cr-t svg{width:104px;height:48px;display:block}
.cr-t .ab{border:0;background:none;color:var(--texto);text-align:left;cursor:pointer;min-height:52px;padding:4px 0;min-width:0}
.cr-t b{display:block;font:700 20px/1.1 var(--tit)}.cr-t .ab span{display:block;font-size:12.5px;line-height:1.35;color:var(--texto2)}
.cr-t .q{width:44px;height:44px;border:0;background:none;color:var(--texto2);font-size:20px;cursor:pointer;border-radius:10px}
.cr-mas{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}.cr-mas .btn{min-height:52px;border-radius:14px;flex:1 1 180px;border-color:rgba(242,244,248,.45);background:rgba(14,26,54,.7);font:700 17px/1.1 var(--tit)}
.cr-cab{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.cr-cab .casa{flex:none}
.cr-nom{flex:1 1 200px;min-width:0;min-height:48px;background:transparent;border:0;border-bottom:2px solid var(--marca);color:var(--texto);font:800 28px/1 var(--tit);padding:4px 2px}
.cr-nom:focus{outline:none;border-color:var(--texto)}
.cr-n{display:flex;align-items:center;gap:4px;background:var(--panel);border-radius:12px;padding:3px}
.cr-n button{width:44px;height:42px;border:0;border-radius:10px;background:var(--panel2);color:var(--texto);font:800 22px/1 var(--tit);cursor:pointer}.cr-n button:active{transform:scale(.95)}
.cr-n input{width:52px;height:42px;border:0;background:none;color:var(--texto);text-align:center;font:800 24px/1 var(--tit);-moz-appearance:textfield}.cr-n input::-webkit-inner-spin-button{display:none}
.cr-n span{font-size:13px;color:var(--texto2);padding-right:10px}
.cr-dos{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(280px,1fr);gap:20px;align-items:start}
.cr-mods{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}
.cr-m{display:flex;flex-direction:column;gap:8px;padding:10px;border:2px solid transparent;border-radius:14px;background:var(--panel);color:var(--texto);text-align:left;cursor:pointer;transition:transform var(--rapida) var(--salida)}
.cr-m:active{transform:scale(.97)}.cr-m[aria-pressed=true]{border-color:var(--texto);background:var(--panel2)}
.cr-m svg{width:100%;height:46px}.cr-m b{font:700 16.5px/1.08 var(--tit)}
.cr-prev{background:var(--panel);border-radius:18px;padding:14px 16px 16px;position:sticky;top:10px}
.cr-prev h2{margin:0 0 4px;font-size:22px}.cr-prev p{margin:0 0 10px;font-size:13px;line-height:1.45;color:var(--texto2)}
.cr-prev .dib{overflow-x:auto;scrollbar-width:thin;background:var(--hondo);border-radius:12px;padding:12px}
.cr-prev .dib svg{display:block;height:150px;width:auto;margin:0 auto}
.cr-num{display:flex;gap:22px;margin:12px 0 0}.cr-num span{font-size:12.5px;color:var(--texto2)}.cr-num b{display:block;font:800 26px/1 var(--tit);color:var(--texto)}
.cr-clubes{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:6px 16px}
.cr-c{display:grid;grid-template-columns:22px 40px 40px minmax(0,1fr) 58px;gap:6px;align-items:center}
.cr-c>span{font:700 15px/1 var(--tit);color:var(--texto3);text-align:right}
.cr-c input[type=color]{width:40px;height:40px;padding:3px;border:1px solid var(--marca);border-radius:9px;background:var(--hondo);cursor:pointer}
.cr-c input[type=text],.cr-c input[type=number]{min-height:42px;width:100%;padding:4px 10px;border:1px solid var(--marca);background:var(--hondo);border-radius:9px;font-size:16px}
.cr-c input[type=number]{text-align:center;padding:4px}
.cr textarea{min-height:150px}
@media(max-width:700px){.cr-lista,.cr-dos{grid-template-columns:minmax(0,1fr)}}
/* elegir paquete: lo primero que se ve""")
CR=r"""/* ---------- crear los torneos propios (jugar sin paquete) ----------
   ui.cr es el borrador: {torneos:[…], clubes:{id:{…}}, sel, tab}. Un torneo es una liga común (con o sin etapas) o una
   copa entre los clubes de otro torneo. Al empezar se convierte en un paquete y se usa el mismo camino que los demás. */
const CR_CLAVE='master-futbol.borrador';
function crNuevo(){return{torneos:[],clubes:{},sel:null,tab:'formato',nid:1,tid:1};}
function crCargar(){try{const x=JSON.parse(localStorage.getItem(CR_CLAVE));if(x&&Array.isArray(x.torneos)&&x.clubes)return{...x,sel:null,tab:'formato'};}catch(e){}return crNuevo();}
function crGuardar(){try{localStorage.setItem(CR_CLAVE,JSON.stringify(ui.cr));}catch(e){}}
const crSel=()=>ui.cr&&ui.cr.torneos.find(t=>t.id===ui.cr.sel);
function crNombre(){
  const us=new Set(Object.values(ui.cr.clubes).map(c=>c.n.toLowerCase())),re=new Set(PACK_BASE.equipos.map(t=>t.n.toLowerCase())),L=Object.values(LUGARES).flatMap(x=>x.split(','));
  for(let k=0;k<300;k++){const n=MOLDES_ES[Math.floor(Math.random()*MOLDES_ES.length)].replace('{}',L[Math.floor(Math.random()*L.length)]);if(!us.has(n.toLowerCase())&&!re.has(n.toLowerCase()))return n;}
  return'Club '+ui.cr.nid;
}
function crClub(n){const C=ui.cr,id='t'+C.nid++,a=TINTAS[Math.floor(Math.random()*TINTAS.length)];let b=a;while(b===a)b=TINTAS[Math.floor(Math.random()*TINTAS.length)];C.clubes[id]={id,n:n||crNombre(),c1:a,c2:b,lv:45+Math.floor(Math.random()*31)};return id;}
function crCantidad(t,n){n=Math.max(2,Math.min(64,n));while(t.teams.length<n)t.teams.push(crClub());while(t.teams.length>n)delete ui.cr.clubes[t.teams.pop()];crReajustar(t);}
// al cambiar la cantidad de clubes, el modelo elegido se vuelve a armar a medida
function crReajustar(t){if(t.modelo&&t.modelo!=='medida'){const m=MODELOS.find(x=>x[0]===t.modelo);ponerModelo(t,m&&t.teams.length>=m[4]?t.modelo:'iv');}}
function crTorneo(){const C=ui.cr,k=C.torneos.filter(t=>t.tipo==='liga').length+1,t={id:'mio'+C.tid++,tipo:'liga',name:k>1?`Torneo ${k}`:'Mi torneo',teams:[],formato:'iv',modelo:'iv',baja:null};C.torneos.push(t);crCantidad(t,8);C.sel=t.id;C.tab='formato';}
function crCopa(){const C=ui.cr,b=C.torneos.filter(t=>t.tipo==='liga');if(!b.length)return;const k=C.torneos.filter(t=>t.tipo==='copa').length+1;C.torneos.push({id:'cop'+C.tid++,tipo:'copa',name:k>1?`Copa ${k}`:'Mi copa',cupos:b.map(t=>({t:t.id,n:t.teams.length})),formato:'eliminacion',grupos:2,pasan:2,iv:false,finalUnica:true,cruces:'sorteo'});C.sel=C.torneos[C.torneos.length-1].id;}
const crCopaN=c=>c.cupos.reduce((s,q)=>{const t=ui.cr.torneos.find(x=>x.id===q.t);return s+(t?Math.min(q.n,t.teams.length):0);},0);
// para dibujar y contar, todo torneo se mira como una lista de etapas
function comoEtapas(t){
  if(t.tipo==='copa'){const n=crCopaN(t),X={teams:Array(n).fill(0)};if(t.formato==='grupos'){const g=Math.max(1,Math.min(t.grupos,Math.floor(n/2)));X.etapas=[{id:'g',n:'Grupos',tipo:'todos',vueltas:t.iv?2:1,zonas:g},{id:'f',n:'Eliminatoria',tipo:'llave',iv:t.iv,finalIV:t.iv&&!t.finalUnica,entran:[E1('g',1,t.pasan)]}];}else X.etapas=[{id:'f',n:'Eliminatoria',tipo:'llave',iv:t.iv,finalIV:t.iv&&!t.finalUnica}];return X;}
  return t.etapas?t:{teams:t.teams,etapas:[{id:'l',n:'Liga',tipo:'todos',vueltas:t.formato==='iv'?2:1}]};
}
function crPartidos(c){return c.etapas.reduce((s,e)=>{const n=cantEtapa(e,c);if(e.tipo==='llave'){const R=rondasLl(n),J=rondasJug(e,R);let k=0,q=n;for(let r=0;r<J;r++){const sg=1<<(R-r-1),j=q-sg;k+=j*partidosRonda(e,r,R);q=sg;}return s+k+(e.tercero&&J===R&&R>1?1:0);}
  const g=gruposDe(e,c);return s+(e.partidos?g.reduce((x,m)=>x+Math.floor(m/2)*Math.min(e.partidos,m%2?m:m-1),0):g.reduce((x,m)=>x+m*(m-1)/2,0)*(e.vueltas||1)+(g.length>1?(e.extra|0)*Math.floor(n/2):0));},0);}
/* el dibujo de un torneo: cada etapa es una columna, con sus tablas o sus cruces. En celeste, los que siguen. */
function dibujoTorneo(c,mini){
  const H=mini?58:150,alto=mini?H:H-38,gap=mini?12:30;let x=0,o='';const cols=[];
  for(const e of c.etapas){
    const n=cantEtapa(e,c);let g='',w=0;
    if(e.tipo==='todos'){
      const G=gruposDe(e,c),z=G.length,cx=z>6?4:z>4?3:z>1?2:1,fy=Math.ceil(Math.min(z,cx*(mini?2:4))/cx),gw=mini?20:z>1?34:58,sx=mini?4:8,sy=mini?5:9;
      const hh=(alto-(fy-1)*sy)/fy;w=cx*gw+(cx-1)*sx;
      const pasa=k=>c.etapas.some(q=>(q.entran||[]).some(y=>y.e===e.id&&k>=(y.desde||1)&&k<=(y.hasta||y.desde||1)));
      const gana=!c.etapas.some(q=>q!==e&&(q.entran||[]).some(y=>y.e===e.id));
      for(let i=0;i<Math.min(z,cx*fy);i++){
        const filas=Math.min(G[i]||1,mini?(fy>1?4:7):Math.max(3,Math.floor((hh+2)/7))),fh=Math.min(mini?6:9,(hh-(filas-1)*(mini?2:2.5))/filas),tt=filas*fh+(filas-1)*(mini?2:2.5),X=(i%cx)*(gw+sx),Y=Math.floor(i/cx)*(hh+sy)+(hh-tt)/2;
        for(let k=0;k<filas;k++)g+=`<rect x="${X.toFixed(1)}" y="${(Y+k*(fh+(mini?2:2.5))).toFixed(1)}" width="${gw}" height="${Math.max(1.5,fh).toFixed(1)}" rx="1.5" fill="${pasa(k+1)?'#4FB3F0':gana&&k===0&&!i?'#F2C230':'#34508A'}"/>`;
      }
    }else{
      const R=rondasLl(n),J=rondasJug(e,R),D=Math.min(J,mini?3:4),ini=J-D,cw=mini?13:30,s2=mini?7:16;w=D*cw+(D-1)*s2;const cen=[];
      for(let r=0;r<D;r++){const q=Math.max(1,1<<(R-1-ini-r)),v=Math.min(q,mini?4:8);cen[r]=[];
        for(let k=0;k<v;k++){const Y=alto*(k+.5)/v,X=r*(cw+s2),bh=Math.min(mini?4.5:7,alto/v/2-1.5),ult=R-1-ini-r===0;
          cen[r].push(Y);g+=`<rect x="${X}" y="${(Y-bh-.8).toFixed(1)}" width="${cw}" height="${bh.toFixed(1)}" rx="1.5" fill="${ult?'#F2C230':'#4FB3F0'}"/><rect x="${X}" y="${(Y+.8).toFixed(1)}" width="${cw}" height="${bh.toFixed(1)}" rx="1.5" fill="#34508A"/>`;
          if(r&&cen[r-1].length===v*2){const a=cen[r-1][k*2],b=cen[r-1][k*2+1],m=X-s2/2;g+=`<path d="M${X-s2} ${a.toFixed(1)}H${m}V${b.toFixed(1)}H${X-s2}M${m} ${Y.toFixed(1)}H${X}" fill="none" stroke="#7D89A3" stroke-width="1"/>`;}
        }}
    }
    if(!w)w=10;
    const et=mini?0:Math.max(w,Math.min(120,e.n.length*6.6)),dx=mini?0:(et-w)/2;cols.push([x,et||w]);
    o+=`<g transform="translate(${(x+dx).toFixed(1)} 0)">${g}</g>`;
    if(!mini){const f=fechasEtapa(e,c),nm=e.n.length>19?e.n.slice(0,18)+'…':e.n;o+=`<text x="${x+et/2}" y="${H-20}" text-anchor="middle" fill="#F2F4F8" font-size="12.5" font-weight="600">${esc(nm)}</text><text x="${x+et/2}" y="${H-5}" text-anchor="middle" fill="#A7B2C8" font-size="11">${f} ${f===1?'fecha':'fechas'}</text>`;}
    x+=(et||w)+gap;
  }
  for(let i=1;i<cols.length;i++){const a=cols[i-1][0]+cols[i-1][1]+(mini?2:7),b=cols[i][0]-(mini?2:7);o+=`<path d="M${a} ${alto/2}H${b}m${mini?-3:-5} ${mini?-3:-4}l${mini?3:5} ${mini?3:4}l${mini?-3:-5} ${mini?3:4}" fill="none" stroke="#A7B2C8" stroke-width="${mini?1.2:1.6}" stroke-linecap="round" stroke-linejoin="round"/>`;}
  const W=Math.max(10,x-gap);
  return`<svg viewBox="-2 0 ${W+4} ${H}" ${mini?'preserveAspectRatio="xMinYMid meet"':`width="${W+4}"`} aria-hidden="true">${o}</svg>`;
}
function crResumen(t){
  if(t.tipo==='copa')return`${crCopaN(t)} clubes, ${t.formato==='grupos'?`${t.grupos} grupos y cruces`:'eliminación directa'}`;
  const m=MODELOS.find(x=>x[0]===modeloDe(t)),b=t.baja&&ui.cr.torneos.find(x=>x.id===t.baja.a);
  return`${t.teams.length} clubes, ${(m?m[1]:'formato propio').toLowerCase()}${b?`. Bajan ${t.baja.n} a ${b.name}`:''}`;
}
function vCrear(){
  const C=ui.cr,t=crSel();if(t)return vCrearUno(t);
  const ligs=C.torneos.filter(x=>x.tipo==='liga');
  return`<div class="inicio">${escenaEstadio()}<div class="bv-velo"></div><div class="cr"><div class="cr-lista"><section class="cr-izq"><h1>Armá tus torneos</h1><p>${C.torneos.length?'Podés sumar todos los que quieras. Después, con la partida empezada, los seguís cambiando desde Armado.':'Una liga con tus amigos, un Mundial, una copa: elegís el formato, los clubes y sus nombres.'}</p>
<button class="btn prim g" data-act="crEmpezar" ${ligs.length?'':'disabled'}>${ligs.length?'Empezar a jugar':'Primero creá un torneo'}</button><div class="cr-links"><button data-act="crSalir">Volver</button><button data-act="crAzar">Que lo arme el juego</button></div></section>
<section>${C.torneos.length?`<ul class="cr-tor">${C.torneos.map(x=>`<li class="cr-t">${dibujoTorneo(comoEtapas(x),true)}<button class="ab" data-act="crAbrir" data-v="${x.id}"><b>${esc(x.name)}</b><span>${esc(crResumen(x))}</span></button><button class="q" data-act="crQuitar" data-v="${x.id}" aria-label="Quitar ${esc(x.name)}">×</button></li>`).join('')}</ul>`:''}<div class="cr-mas"><button class="btn" data-act="crMas">Crear un torneo</button>${ligs.length?`<button class="btn" data-act="crMasCopa">Copa entre mis clubes</button>`:''}</div></section></div></div></div>`;
}
function vCrearUno(t){
  const C=ui.cr,copa=t.tipo==='copa',E=comoEtapas(t),err=copa?(crCopaN(t)<2?['Hacen falta al menos dos clubes']:[]):t.etapas?revisarEtapas(t):[],F=err.length?0:E.etapas.reduce((s,e)=>s+fechasEtapa(e,E),0),P=err.length?0:crPartidos(E);
  const cab=`<div class="cr-cab"><button class="casa" data-act="crListo" aria-label="Volver a mis torneos"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><input class="cr-nom" type="text" value="${esc(t.name)}" data-ch="crNom" aria-label="Nombre del torneo" maxlength="40">${copa?'':`<div class="cr-n"><button data-act="crN" data-v="-1" aria-label="Un club menos">−</button><input type="number" min="2" max="64" value="${t.teams.length}" data-ch="crN" aria-label="Cantidad de clubes"><button data-act="crN" data-v="1" aria-label="Un club más">+</button><span>clubes</span></div>`}<button class="btn prim" data-act="crListo">Listo</button></div>`;
  const prev=`<aside class="cr-prev"><h2>Así se juega</h2>${err.length?`<p class="aviso">Así no se puede jugar: ${esc(err.join('; '))}.</p>`:`<div class="dib">${dibujoTorneo(E)}</div><div class="cr-num"><span><b class="num">${F}</b>${F===1?'fecha':'fechas'}</span><span><b class="num">${P}</b>${P===1?'partido':'partidos'}</span></div>`}</aside>`;
  if(copa){
    const ls=C.torneos.filter(x=>x.tipo==='liga');
    return`<div class="cr">${cab}<div class="cr-dos"><div>
<h2 style="margin-top:4px">Quiénes la juegan</h2>${ls.map(x=>{const q=t.cupos.find(y=>y.t===x.id),n=q?q.n:0;return`<div class="em-entra" style="margin-bottom:8px"><b style="flex:1 1 150px">${esc(x.name)}</b>${segm('crCupo',[['0','Nadie'],['m','Los mejores'],['t','Todos']],!n?'0':n>=x.teams.length?'t':'m',`data-id="${x.id}"`)}${n&&n<x.teams.length?`<input type="number" min="1" max="${x.teams.length}" value="${n}" data-ch="crCupoN" data-id="${x.id}" aria-label="Cuántos">`:''}</div>`;}).join('')}<p class="nota">Los mejores salen de la tabla de la temporada anterior.</p>
<h2>Formato</h2><div class="campo">${segm('crCF',[['eliminacion','Eliminación directa'],['grupos','Grupos y eliminatoria']],t.formato)}</div>${t.formato==='grupos'?`<div class="fila"><label class="campo"><span>Grupos</span><input type="number" min="1" max="16" value="${t.grupos}" data-ch="crCG"></label><label class="campo"><span>Pasan de cada uno</span><input type="number" min="1" max="8" value="${t.pasan}" data-ch="crCP"></label></div>`:''}
<div class="campo"><span>Cruces</span>${segm('crCI',[['no','Un partido'],['si','Ida y vuelta']],t.iv?'si':'no')}</div><div class="campo"><span>Final</span>${segm('crCU',[['si','Única, en cancha neutral'],['no','Igual que los cruces']],t.finalUnica?'si':'no')}</div><div class="campo"><span>Se cruzan</span>${segm('crCZ',[['sorteo','Por sorteo'],['posicion','El mejor con el peor']],t.cruces)}</div></div>${prev}</div></div>`;
  }
  const n=t.teams.length,mod=modeloDe(t),tab=C.tab;
  let c='';
  if(tab==='formato')c=`<div class="cr-dos"><div class="cr-mods">${MODELOS.filter(m=>n>=m[4]).map(([k,a])=>{const x={teams:t.teams,formato:k==='i'?'i':'iv',tipo:'liga'};ponerModelo(x,k);return`<button class="cr-m" data-act="emModelo" data-v="${k}" aria-pressed="${k===mod}">${dibujoTorneo(comoEtapas(x),true)}<b>${a}</b></button>`;}).join('')}<button class="cr-m" data-act="crMedida" aria-pressed="${mod==='medida'}"><svg viewBox="0 0 90 46" preserveAspectRatio="xMinYMid meet" aria-hidden="true"><g fill="none" stroke="#7D89A3" stroke-width="1.6" stroke-dasharray="4 3"><rect x="1" y="6" width="22" height="34" rx="3"/><rect x="34" y="6" width="22" height="34" rx="3"/><rect x="67" y="6" width="22" height="34" rx="3"/></g><path d="M45 17v12M39 23h12" stroke="#F2F4F8" stroke-width="2" stroke-linecap="round"/></svg><b>Inventar el mío</b></button></div>
<div>${prev.replace('</h2>',`</h2><p>${esc(mod==='medida'?'Tu propio formato, parte por parte.':(MODELOS.find(x=>x[0]===mod)||[])[2]||'')}</p>`).replace('</aside>',`${mod==='medida'?'':'<button class="btn chico" style="margin-top:14px" data-act="crMedida">Cambiarle cosas</button>'}</aside>`)}${mod==='medida'?`<div style="margin-top:14px">${editorEtapas(t,true)}</div>`:''}</div></div>`;
  if(tab==='clubes')c=ui.crPegar?`<label class="campo" style="max-width:520px"><span>Un nombre por renglón. Se arma con esa cantidad de clubes.</span><textarea id="crTxt" spellcheck="false">${esc(t.teams.map(k=>C.clubes[k].n).join('\n'))}</textarea></label><div class="acciones"><button class="btn prim" data-act="crPegarOk">Usar esta lista</button><button class="btn" data-act="crPegar">Cancelar</button></div>`:
`<div class="acciones" style="margin-bottom:12px"><button class="btn chico" data-act="crPegar">Escribir la lista de una</button><button class="btn chico" data-act="crInventa">Inventar otros nombres</button><button class="btn chico" data-act="crParejo">Todos del mismo nivel</button><button class="btn chico" data-act="crNivel">Niveles al azar</button></div>
<div class="cr-clubes">${t.teams.map((k,i)=>{const q=C.clubes[k];return`<div class="cr-c"><span class="num">${i+1}</span><input type="color" value="${q.c1}" data-ch="crC1" data-id="${k}" aria-label="Color 1 de ${esc(q.n)}"><input type="color" value="${q.c2}" data-ch="crC2" data-id="${k}" aria-label="Color 2 de ${esc(q.n)}"><input type="text" value="${esc(q.n)}" data-ch="crCN" data-id="${k}" aria-label="Nombre del club ${i+1}" maxlength="32"><input type="number" min="0" max="100" value="${q.lv}" data-ch="crCL" data-id="${k}" aria-label="Nivel de ${esc(q.n)}"></div>`;}).join('')}</div><p class="nota">El número es el nivel, de 0 a 100: cuanto más alto, más gana. Con todos iguales, puede salir campeón cualquiera.</p>`;
  if(tab==='reglas'){const ot=C.torneos.filter(x=>x.tipo==='liga'&&x!==t&&!(x.baja&&x.baja.a===t.id));
    c=`<div style="max-width:560px">${reglasTabla(t)}<label class="campo"><span>Los últimos bajan a</span><select data-ch="crB"><option value="">Nadie desciende</option>${ot.map(x=>`<option value="${x.id}" ${t.baja&&t.baja.a===x.id?'selected':''}>${esc(x.name)}</option>`).join('')}<option value="__nueva">Una división nueva…</option></select></label>${t.baja?`<div class="fila"><label class="campo"><span>Cuántos bajan</span><input type="number" min="0" max="${Math.max(1,n-2)}" value="${t.baja.n}" data-ch="crBN"></label><label class="campo"><span>Cuántos suben</span><input type="number" min="0" max="20" value="${t.baja.up}" data-ch="crBU"></label></div>`:''}</div>`;}
  return`<div class="cr">${cab}<div>${segm('crTab',[['formato','Formato'],['clubes','Clubes'],['reglas','Reglas']],tab)}</div>${c}</div>`;
}
function crPack(){
  const C=ui.cr,us=new Set(C.torneos.flatMap(t=>t.teams||[]));
  const pk={formato:'master-futbol-pack',version:1,nombre:'Mis torneos',autor:'',descripcion:'Torneos y clubes propios.',anio:PACK_BASE.anio,paises:{MIO:'Mis torneos'},equipos:Object.values(C.clubes).filter(c=>us.has(c.id)).map(c=>({id:c.id,n:c.n,p:'MIO',lv:c.lv,c1:c.c1,c2:c.c2})),competiciones:[],clasicos:[]};
  const L=C.torneos.filter(t=>t.tipo==='liga'),tier=t=>{const u=L.find(x=>x.baja&&x.baja.a===t.id);return u?Math.min(4,tier(u)+1):1;};
  for(const t of L){const o={id:t.id,type:'liga',name:t.name,p:'MIO',tier:tier(t),formato:t.formato==='i'?'i':'iv',baja:t.baja&&L.some(x=>x.id===t.baja.a)?{...t.baja}:null,teams:t.teams.slice()};for(const k of['etapas','campeon','modelo','puntos','desempate','descenso','promTemp'])if(t[k]!=null)o[k]=clone(t[k]);if(o.etapas&&revisarEtapas(o).length){delete o.etapas;delete o.campeon;}pk.competiciones.push(o);}
  for(const t of C.torneos.filter(t=>t.tipo==='copa'&&crCopaN(t)>=2))pk.competiciones.push({...COPA0,id:t.id,name:t.name,p:'MIO',cuando:'durante',formato:t.formato,grupos:t.grupos,pasan:t.pasan,gruposIV:t.iv,llavesIV:t.iv,finalUnica:t.finalUnica,cruces:t.cruces,fuentes:t.cupos.filter(q=>q.n>0&&L.some(x=>x.id===q.t)).map(q=>({liga:q.t,desde:1,hasta:q.n}))});
  return pk;
}
"""
rep("/* ---------- elegir paquete ---------- */",CR+"/* ---------- elegir paquete ---------- */")
rep("  if(enBienvenida()){setTimeout(bvPreguntar);return vBienvenida();}","  if(ui.cr)return vCrear();\n  if(enBienvenida()){setTimeout(bvPreguntar);return vBienvenida();}")
rep("<b>Jugar sin paquete</b><span>Con clubes inventados</span>","<b>Crear mis torneos</b><span>Sin paquete</span>")
rep("  if(ps.length","  if(ps.length") if False else None
rep("  const mio=S.miPais&&ps.includes(S.miPais)?S.miPais:null;","  if(ps.length<2)return'';\n  const mio=S.miPais&&ps.includes(S.miPais)?S.miPais:null;")
rep("  const P=ui.panel,L=P&&P.t==='liga'?comp(P.id):null,C=","  const P=ui.panel,L=ui.cr?crSel():P&&P.t==='liga'?comp(P.id):null,C=")
rep("  const L=P&&P.t==='liga'?comp(P.id):null,C=","  const L=ui.cr?crSel():P&&P.t==='liga'?comp(P.id):null,C=")
rep("function cambioDeArmado(){if(","function cambioDeArmado(){if(ui.cr)return crGuardar();if(")
i=s.index("    case'bvSin':");j=s.index("\n",i)
s=s[:i]+r"""    case'bvSin':ui.cr=crCargar();if(!ui.cr.torneos.length)ui.cr=crNuevo();break;
    case'crSalir':ui.cr=null;ui.bv=null;break;
    case'crAzar':if(!S.sinElegir&&!confirm(AVISO_NUEVA))return;ui.cr=null;aplicarPack(packInventado());bvTermina();return;
    case'crMas':crTorneo();crGuardar();break;
    case'crMasCopa':crCopa();crGuardar();break;
    case'crAbrir':ui.cr.sel=v;ui.cr.tab='formato';ui.emAb=null;break;
    case'crQuitar':{const K=ui.cr,t=K.torneos.find(x=>x.id===v);if(!confirm(`¿Quitar “${t.name}”?`))return;K.torneos=K.torneos.filter(x=>x!==t);(t.teams||[]).forEach(k=>delete K.clubes[k]);K.torneos.forEach(x=>{if(x.baja&&x.baja.a===v)x.baja=null;if(x.cupos)x.cupos=x.cupos.filter(q=>q.t!==v);});crGuardar();break;}
    case'crListo':ui.cr.sel=null;ui.crPegar=false;crGuardar();break;
    case'crTab':ui.cr.tab=v;ui.crPegar=false;break;
    case'crN':crCantidad(L,L.teams.length+(+v));crGuardar();break;
    case'crMedida':if(!L.etapas){L.etapas=[{id:'e1',n:'Fase regular',tipo:'todos',vueltas:L.formato==='i'?1:2}];L.campeon='anual';}L.modelo='medida';ui.emAb=null;crGuardar();break;
    case'crPegar':ui.crPegar=!ui.crPegar;break;
    case'crPegarOk':{const ns=$('#crTxt').value.split('\n').map(x=>x.trim().slice(0,32)).filter(Boolean).slice(0,64);if(ns.length<2)return;crCantidad(L,ns.length);ns.forEach((n,k)=>ui.cr.clubes[L.teams[k]].n=n);ui.crPegar=false;crGuardar();break;}
    case'crInventa':L.teams.forEach(k=>ui.cr.clubes[k].n='');L.teams.forEach(k=>ui.cr.clubes[k].n=crNombre());crGuardar();break;
    case'crParejo':L.teams.forEach(k=>ui.cr.clubes[k].lv=60);crGuardar();break;
    case'crNivel':L.teams.forEach(k=>ui.cr.clubes[k].lv=45+Math.floor(Math.random()*31));crGuardar();break;
    case'crCupo':{const id2=b.dataset.id,t=ui.cr.torneos.find(x=>x.id===id2);let q=L.cupos.find(x=>x.t===id2);if(!q)L.cupos.push(q={t:id2,n:0});q.n=v==='0'?0:v==='t'?t.teams.length:Math.max(1,Math.floor(t.teams.length/2));crGuardar();break;}
    case'crCF':L.formato=v;crGuardar();break;
    case'crCI':L.iv=v==='si';crGuardar();break;
    case'crCU':L.finalUnica=v==='si';crGuardar();break;
    case'crCZ':L.cruces=v;crGuardar();break;
    case'crEmpezar':{if(!S.sinElegir&&!confirm(AVISO_NUEVA))return;const pk=crPack(),er=aplicarPack(pk);if(er.length){alert('No se pudo armar: '+er.join(' '));return;}ui.cr=null;ui.bv=null;ui.cambiaPack=false;delete S.sinElegir;S.miPais='MIO';ajustarUi();usarMiPais();ui.tab='ligas';guardarYa();break;}"""+s[j:]
rep("function crNuevo(){","const AVISO_NUEVA='Vas a empezar una partida nueva y la actual se pierde. Si la querés conservar, guardala antes en un archivo desde Armado.';\nfunction crNuevo(){")
rep("    case'emN':if(v.trim())","""    case'crNom':if(v.trim())L.name=v.trim();crGuardar();break;
    case'crN':crCantidad(L,num(v,2,64));crGuardar();break;
    case'crCN':if(v.trim())ui.cr.clubes[id].n=v.trim();crGuardar();break;
    case'crCL':ui.cr.clubes[id].lv=num(v,0,100);crGuardar();break;
    case'crC1':ui.cr.clubes[id].c1=v;crGuardar();return;
    case'crC2':ui.cr.clubes[id].c2=v;crGuardar();return;
    case'crCupoN':{const q=L.cupos.find(x=>x.t===id);if(q)q.n=num(v,1,64);crGuardar();break;}
    case'crCG':L.grupos=num(v,1,16);crGuardar();break;
    case'crCP':L.pasan=num(v,1,8);crGuardar();break;
    case'crB':{let a=v;if(v==='__nueva'){const C2=ui.cr,k={id:'mio'+C2.tid++,tipo:'liga',name:'Segunda división',teams:[],formato:'iv',modelo:'iv',baja:null};C2.torneos.push(k);crCantidad(k,L.teams.length);k.teams.forEach(q=>C2.clubes[q].lv=Math.max(5,C2.clubes[q].lv-12));a=k.id;}L.baja=a?{a,n:Math.min(2,L.teams.length-1),up:Math.min(2,L.teams.length-1)}:null;crGuardar();break;}
    case'crBN':L.baja.n=num(v,0,20);crGuardar();break;
    case'crBU':L.baja.up=num(v,0,20);crGuardar();break;
    case'emN':if(v.trim())""")
rep("if(P.t==='datos'){","if(P.t==='datos'){") 
open(f,'w').write(s)
