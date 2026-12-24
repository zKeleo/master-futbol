# El estilo del logo en todo el juego: piezas inclinadas de dos tonos, títulos en lengüeta, nivel en chapa de color y el estadio de fondo.
# Solo presentación: no toca la simulación. Se corre último, después de parche_inicio.
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# --- el nivel en chapa: el color dice qué tan bueno es
rep("function mrcLista(){","""const nvC=n=>n>=80?'n5':n>=70?'n4':n>=60?'n3':n>=50?'n2':'n1';
// en pantallas de 740 o más, la lista va a la izquierda y la ficha del elegido a la derecha
const mrcDos=()=>innerWidth>=740;
function mrcFicha(l){
  const q=ui.mrcS,x=q&&l.find(([j,t])=>t===q.t&&jk(j)===q.k)||l[0],[j,t,v]=x,V=mrcVentana(),[a,b]=colores(S.teams[t]);
  return`<section class="mc-p fj" style="--c1:${a};--c2:${b}"><header>${camiseta(t,j[1]||'',j[2]==='P',82)}<div><b>${esc(j[0])}</b><button class="mrc-c" data-act="equipo" data-id="${t}">${dot(t)}<span>${esc(nombre(t))}</span></button></div><em class="nv ${nvC(j[5])}">${j[5]}</em></header><dl><div class="g"><dt>Puesto</dt><dd>${PUESTO[j[2]]}</dd></div><div class="g"><dt>Edad</dt><dd>${edadJ(j)} años</dd></div><div><dt>Puede llegar</dt><dd>${teTx(j,t,'hasta ')}</dd></div><div><dt>Vale</dt><dd>${plata(v)}</dd></div></dl><button class="btn${V.ab?' prim':''}" data-act="mrcVer" data-id="${t}" data-v="${esc(jk(j))}">${V.ab?'Hacer una oferta':'Ver si querría venir'}</button></section>`;
}
function mrcLista(){""")
i=s.index("  return`<div class=\"mf enc\"><span></span><span>${V.ab?V.tx:'Jugador'}");
s=s[:i]+"""  if(mrcDos()){const e=ui.mrcS&&l.some(([j,t])=>t===ui.mrcS.t&&jk(j)===ui.mrcS.k)?ui.mrcS:{t:l[0][1],k:jk(l[0][0])};
    return`<div class="mrc-l">${V.ab?`<p class="mrc-ab">${V.tx}</p>`:''}${l.slice(0,40).map(([j,t,v])=>`<button class="mf m2" data-act="mrcSel" data-id="${t}" data-v="${esc(jk(j))}" aria-pressed="${t===e.t&&jk(j)===e.k}">${dot(t)}<span class="no">${esc(j[0])}<small>${PUESTO[j[2]]}, ${edadJ(j)} años</small></span><span class="r num">${plata(v)}</span><span class="nv ${nvC(j[5])}">${j[5]}</span></button>`).join('')}${l.length>40?'<p class="nota mrc-fin">Estos son los primeros 40. Escribí un nombre o usá los filtros para ver otros.</p>':''}</div>${mrcFicha(l.slice(0,40))}`;}
"""+s[i:]
rep('<div class="mrc-l" id="mrcL">${mrcLista()}</div>','<div class="${mrcDos()?\'mrc-2\':\'mrc-l\'}" id="mrcL">${mrcLista()}</div>')
rep("    case'mrcVer':mrcAbrir(id,v);return true;","    case'mrcVer':mrcAbrir(id,v);return true;\n    case'mrcSel':ui.mrcS={t:id,k:v};return true;")
rep('<span class="r nv">${j[5]}</span>','<span class="r nv ${nvC(j[5])}">${j[5]}</span>',2)
rep('<span class="nv">${j[5]}</span>','<span class="nv ${nvC(j[5])}">${j[5]}</span>')
rep('<span class="nv">${p0?Math.round(mcRinde(j,p0)):j[5]}</span>','<span class="nv ${nvC(p0?Math.round(mcRinde(j,p0)):j[5])}">${p0?Math.round(mcRinde(j,p0)):j[5]}</span>')
rep('h+=`<div class="cab"><h1>${esc(d.name)}</h1><p class="sub">${PAISES[d.p]}, temporada','h+=`<div class="cab liga-cab"><h1>${esc(d.name)}</h1><p class="sub">${PAISES[d.p]}, temporada')
# en la lista angosta de suplentes, los nombres largos van con la inicial
rep("<span class=\"no\">${esc(j[0])}${l?`<small>Lesionado,","<span class=\"no\">${esc(j[0].length>16?j[0][0]+'. '+j[0].split(' ').slice(1).join(' '):j[0])}${l?`<small>Lesionado,")
# más aire entre los jugadores: cada formación con sus lugares, pensados para que ningún nombre toque a otro
i=s.index("const mcSlots=f=>{");j=s.index("return o;};",i)+len("return o;};")
s=s[:i]+"""const LUG={'4-3-3':[[31,13],[25,38],[25,62],[31,87],[54,13],[49,50],[54,87],[78,15],[84,50],[78,85]],'4-4-2':[[31,13],[25,38],[25,62],[31,87],[56,13],[48,37],[48,63],[56,87],[80,31],[80,69]],
  '4-2-3-1':[[31,13],[25,38],[25,62],[31,87],[46,34],[46,66],[66,15],[62,50],[65,85],[85,50]],'3-5-2':[[31,16],[27,50],[31,84],[57,12],[44,34],[62,50],[44,66],[57,88],[82,31],[82,69]],'5-3-2':[[42,13],[24,29],[36,50],[24,71],[42,87],[62,15],[57,50],[62,85],[82,31],[82,69]]};
const mcSlots=f=>{const k=FORMAS[f]?f:'4-3-3',[d,m]=FORMAS[k];return[['P',8,50],...LUG[k].map(([x,y],i)=>[i<d?'D':i<d+m?'M':'A',x,y])];};"""+s[j:]
# en la canchita, el nivel va al lado de la camiseta y el nombre solo abajo: así un apellido largo no choca con nada
rep("""`<span class="${mcEn(k)<68?'cans':''}">${esc(apellidoJ(j[0],j[3]))} <em>${Math.round(mcRinde(j,p))}</em></span>`""","""jugNom(j,mcEn(k)<68)+jugNv(Math.round(mcRinde(j,p)))""")
rep("function vMcEq(){","""// el apellido, más chico cuanto más largo, y el nivel en su chapa
const jugNom=(j,can)=>{const a=apellidoJ(j[0],j[3]);return`<span class="jn${can?' cans':''}${a.length>11?' xl':a.length>9?' l':''}">${esc(a)}</span>`;},jugNv=n=>`<em class="jv ${nvC(n)}">${n}</em>`;
function vMcEq(){""")
css=r"""
/* ===== el estilo del logo, en todo el juego =====
   La forma de las piezas (inclinadas, en dos tonos y con borde fino) sale de las letras del logo. Va al final para mandar sobre lo anterior. */
:root{--bd:#2C467F;--bd2:#4C7FC4;--alto:rgba(38,59,109,.95);--bajo:rgba(25,41,80,.95);--pan:rgba(20,33,68,.95)}
body:not(.en-inicio){background:none}
body:not(.en-inicio)::before,.mcw::before{content:"";position:fixed;inset:0;z-index:-1;background:linear-gradient(rgba(9,17,38,.8),rgba(12,22,48,.86) 45%,rgba(12,22,48,.72)),url(estadio.webp) center/cover}
.mcw{isolation:isolate}
/* botones, filtros y pestañas */
.btn,.chip,.casa,.tabs button,.seg button,.ec-seg button{position:relative;isolation:isolate;background:none!important;border-color:transparent!important;border-radius:0!important;box-shadow:none!important}
.btn::before,.chip::before,.casa::before,.seg button::before,.ec-seg button::before,.tabs button::before{content:"";position:absolute;inset:0;z-index:-1;transform:skewX(-14deg);border-radius:6px;border:1.5px solid var(--bd2);background:linear-gradient(var(--alto) 50%,var(--bajo) 50%);transition:border-color 120ms ease-out,filter 120ms ease-out}
@media(hover:hover){.btn:not(.prim):not(.lleno):hover::before,.chip:not([aria-pressed=true]):hover::before,.casa:hover::before,.tabs button:hover::before{filter:brightness(1.18)}}
.btn:focus-visible,.chip:focus-visible,.casa:focus-visible,.tabs button:focus-visible,.seg button:focus-visible{outline:2px solid var(--texto);outline-offset:4px}
.casa{margin:0 4px}.casa::before,.chip::before,.seg button::before,.ec-seg button::before{border-color:var(--bd)}
.btn.prim{color:var(--fondo)}.btn.prim::before{border-color:#EEFFC0;background:linear-gradient(#D3F768 50%,var(--lima) 50%);box-shadow:0 4px 0 #7C9F22}.btn.prim:active{transform:translateY(2px)}.btn.prim:active::before{box-shadow:0 2px 0 #7C9F22}
.btn.prim:disabled::before{filter:grayscale(.7) brightness(.8)}.btn.lleno{color:var(--fondo)!important}.btn.lleno::before{border-color:#fff;background:linear-gradient(#fff 50%,#DDE4F0 50%)}.btn.riesgo::before{border-color:var(--desc)}.btn.liso::before{display:none}
.top .btn.prim,.mc-top .btn.prim{padding:0 22px;margin-right:6px}
.chip[aria-pressed=true],.seg button[aria-pressed=true],.ec-seg button[aria-pressed=true]{color:var(--fondo)}.chip[aria-pressed=true]::before,.seg button[aria-pressed=true]::before,.ec-seg button[aria-pressed=true]::before{border-color:#fff;background:linear-gradient(#fff 50%,#DDE4F0 50%)}
.seg,.ec-seg,.mc-pasos,.lp-cab .seg{background:none!important;border:0!important;border-radius:0!important;padding:0 6px!important;gap:5px;overflow:visible}.seg button+button{border-left:0}.seg button,.ec-seg button{padding:0 16px!important}
.chips.linea{padding:0 7px;gap:6px}
.con-mc .top,.top{padding-top:10px}
.tabs{gap:3px;padding-left:calc(max(3vw,16px) + 6px);border-bottom:1.5px solid var(--bd);background:none}.tabs button{padding:0 15px;margin-bottom:0;border-bottom:0}.tabs button::before{border-radius:6px 6px 0 0;border:0;background:rgba(24,39,77,.72)}.tabs button[aria-current=true]::before{background:linear-gradient(#304C8C 50%,#263D74 50%);border-bottom:3px solid var(--lima)}.tabs button[aria-current=true]{color:#fff}
/* paneles con el título en lengüeta */
.mc-p,.mrc-l,.rt-d,.ec-an,.pa-c,.nm-c,.vitrina,.historia>div{border:1px solid var(--bd)}.mc-p,.mrc-l,.rt-d,.vitrina,.historia>div{background:var(--pan)}
.mc-p{--py:14px;--px:16px;padding:var(--py) var(--px);border-radius:12px}.est .mc-p{--py:9px;--px:14px;padding:var(--py) var(--px)}.can .mc-p{--py:8px}.can.dos .mc-p,.can.uno .mc-p,.fp .mc-p{--py:12px}.can .mc-p,.can.dos .mc-p,.can.uno .mc-p,.fp .mc-p{padding:var(--py) var(--px)}.ec-cu .mc-p{--py:12px;--px:14px;padding:var(--py) var(--px)}.ec-det{--py:12px;padding:var(--py) var(--px)!important}
.mc-p>h2:first-child,.fp .mc-p>h2:first-child,.ec-cu .mc-p>h2:first-child,.ec-det>h2:first-child{align-self:flex-start;width:fit-content;max-width:100%;box-sizing:border-box;margin:calc(var(--py)*-1) 0 8px calc(var(--px)*-1);padding:8px 30px 8px var(--px);font:700 17px/1.15 var(--tit);background:linear-gradient(#304C8C 50%,#263D74 50%);clip-path:polygon(0 0,100% 0,calc(100% - 9px) 100%,0 100%);border-radius:11px 0 0 0}
.mc-sup .mc-p{padding:0 4px 4px}.mc-sup .mc-p>h2:first-child{margin:0 0 4px -4px;padding-left:14px}
.can-jo,.ec-an{border:1px solid var(--bd2);border-radius:12px;background:linear-gradient(#304C8C,#223969)}
.btn+.btn{margin-left:6px}.mc-f .btn,.mrc-bs .btn{margin-right:5px}
/* la previa */
.mc-duelo .dot{width:78px;height:88px}.mc-duelo em{position:relative;isolation:isolate;padding:6px 14px;font-size:22px;color:var(--texto)}.mc-duelo em::before{content:"";position:absolute;inset:0;z-index:-1;transform:skewX(-14deg);background:linear-gradient(#304C8C 50%,#263D74 50%);border-radius:4px}.mc-duelo b{font-size:23px}
.mc-fo b,.mc-fo i,.mc-fo u{border-radius:3px}
/* el nivel en chapa */
.nv.n1,.nv.n2,.nv.n3,.nv.n4,.nv.n5{position:relative;isolation:isolate;justify-self:end;box-sizing:border-box;min-width:42px;padding:5px 0;text-align:center!important;font:800 20px/1 var(--tit);color:var(--fondo);font-variant-numeric:tabular-nums}
.nv.n1::before,.nv.n2::before,.nv.n3::before,.nv.n4::before,.nv.n5::before{content:"";position:absolute;inset:0 2px;z-index:-1;transform:skewX(-14deg);border-radius:4px;background:linear-gradient(var(--na) 50%,var(--nb) 50%)}
.n1{--na:#7586AB;--nb:#66779D}.n2{--na:#8FB0E4;--nb:#7C9FD7}.n3{--na:#7CCBF7;--nb:#5DB6EA}.n4{--na:#90E6A2;--nb:#74D48A}.n5{--na:#FADB66;--nb:#F0C534}
.mc-lista .jf{grid-template-columns:22px minmax(0,1fr) 28px 40px;gap:5px;padding:0 6px 0 8px}.mc-lista .nv{min-width:38px!important;font-size:18px!important}@media(min-width:701px) and (max-width:999px){.mc-eq{grid-template-columns:minmax(0,1fr) 270px}}@media(min-width:701px) and (max-width:790px){.mc-eq{grid-template-columns:minmax(0,1fr) 236px}.ju .jn{font-size:11px}.ju .jn.l{font-size:10px}.ju .jn.xl{font-size:9.5px}}
/* la cancha */
.cancha{border:1.5px solid var(--bd2)!important;border-radius:12px!important}
.cancha{background:#175640!important}.cancha svg.f{filter:brightness(.8) saturate(.95)}
.ju .cam{filter:drop-shadow(0 2px 2px rgba(3,16,12,.45))}.ju .cam>path:last-of-type{stroke:rgba(242,244,248,.5);stroke-width:.9}.ju .cam text{stroke:rgba(8,18,36,.8);stroke-width:2.6;font-size:15px}
.ju .jn{margin-top:1px;font-size:12px;text-shadow:0 1px 2px rgba(3,18,12,.95)}.ju .jn.l{font-size:11px;letter-spacing:-.01em}.ju .jn.xl{font-size:10px;letter-spacing:-.02em}.ju .cans{color:#FFD08A;padding-bottom:2px;background:linear-gradient(#FFB25B,#FFB25B) bottom/100% 1.5px no-repeat}
.ju .jv{position:absolute;left:calc(50% + 17px);top:8px;isolation:isolate;min-width:21px;padding:2px 0;font:800 13px/1 var(--tit);text-align:center;color:var(--fondo)}.ju .jv::before{content:"";position:absolute;inset:0;z-index:-1;transform:skewX(-14deg);border-radius:3px;background:linear-gradient(var(--na) 50%,var(--nb) 50%)}
@media(min-width:1000px) and (min-height:600px){.ju .jn{font-size:15px!important}.ju .jv{left:calc(50% + 28px);top:16px;min-width:29px;padding:4px 0;font-size:18px}}
.est.rol .ju span{line-height:1.05;margin:0}.est.rol .ju .ro{line-height:1.1;font-size:11px;color:#CFE3D8}
/* la insignia de la temporada, los modos, la tienda y las cajas que se tocan */
.bug-f{clip-path:polygon(0 0,100% 0,calc(100% - 10px) 100%,0 100%);padding-right:8px}.bug{border:1px solid var(--bd);border-radius:8px}
.nm-c{background:linear-gradient(rgba(38,59,109,.96) 46%,rgba(25,41,80,.96) 46%)}.nm-c svg{color:#F7D259}.nm-c:nth-child(2) svg{color:#7CCBF7}.nm-c:nth-child(3) svg{color:#90E6A2}.nm-c.no{background:rgba(20,33,68,.9)}.nm-c.no svg{opacity:.5}
.ti-c,.ti-op,.ec-gr button,.bv-pk,.simvarias,.est-i{border:1px solid var(--bd)!important}.ti-c[aria-pressed=true],.ti-op[aria-pressed=true],.ec-gr button[aria-pressed=true],.bv-pk[aria-pressed=true]{border-color:var(--texto)!important}
.ti-c svg{color:#F7D259}.ti-c em{position:relative;isolation:isolate;border:0!important;background:none!important;color:var(--fondo)}.ti-c em::before{content:"";position:absolute;inset:0;z-index:-1;transform:skewX(-14deg);border-radius:5px;background:linear-gradient(#FADB66 50%,#F0C534 50%)}.ti-c:disabled em::before{filter:grayscale(1)}
/* marcadores y tablas */
.partido{background:var(--pan);border:1px solid var(--bd);border-radius:8px}.partido .res{position:relative;isolation:isolate;background:none}.partido .res::before{content:"";position:absolute;inset:-3px 3px;z-index:-1;transform:skewX(-14deg);background:#0A142C;border:solid var(--bd2);border-width:0 2px;border-radius:2px}.partido .res.pend,.partido.oculto .res{border:0}
.scroll:has(>.t){border:1px solid var(--bd);border-radius:10px}table.t{background:var(--pan)}.t td.pos{width:38px;clip-path:polygon(0 0,100% 0,calc(100% - 7px) 100%,0 100%);padding-right:8px!important}
.copas-fila>.chip{overflow:visible;margin-right:6px}
.et-camino{padding:2px 7px}.et-camino button,.pt-abrir{position:relative;isolation:isolate;background:none!important;border-color:transparent!important;box-shadow:none!important}.et-camino button::before,.pt-abrir::before{content:"";position:absolute;inset:0;z-index:-1;transform:skewX(-14deg);border-radius:6px;border:1.5px solid var(--bd);background:linear-gradient(var(--alto) 50%,var(--bajo) 50%)}.et-camino button{border-radius:0!important;overflow:visible!important}.et-camino button[aria-pressed=true]::before{border-color:#fff;background:linear-gradient(#fff 50%,#DDE4F0 50%)}
@media(max-height:480px) and (min-width:800px){.liga-cab{height:0;margin:0!important;position:relative;top:-55px;display:flex!important;justify-content:flex-end}.liga-cab h1,.liga-cab .sub{display:none}.liga-cab .pt-abrir{margin:0 6px 0 auto;height:44px}.selector:has(+.liga-cab){padding-right:180px}}
@media(max-height:480px){.et-camino{margin-bottom:10px}.et-camino button{flex-direction:row!important;align-items:center!important;justify-content:center;gap:7px;min-height:40px!important;height:40px;padding:0 15px!important}}
/* el mercado: la lista y la ficha */
.mrc-f select,.mrc-b{border-radius:8px;border:1.5px solid var(--bd);background-color:var(--pan)}.mrc-f{padding-right:6px}
.mrc-2{display:grid;grid-template-columns:minmax(0,1.32fr) minmax(0,1fr);gap:14px;align-items:start}.mrc-2 .mrc-l{padding:6px;display:grid;gap:5px;border-radius:12px}.mrc-ab{margin:3px 8px 2px;font-size:13px;color:var(--texto2)}
.mf.m2{grid-template-columns:30px minmax(0,1fr) auto 48px;min-height:48px;padding:0 6px 0 10px;border:1px solid transparent;border-radius:8px;background:rgba(38,59,109,.42)}.mf.m2[aria-pressed=true]{background:#2F4B8B;border-color:var(--texto)}.mf.m2 .num{font-size:17px}.mf.m2 .no{font-weight:600}.mf.m2 small{font-weight:400}.mf.m2[aria-pressed=true] small{color:var(--texto)}
.fj{position:sticky;top:10px;padding:0!important;overflow:hidden}.fj header{position:relative;isolation:isolate;display:flex;align-items:center;gap:12px;padding:12px 14px;min-height:92px;box-sizing:border-box}.fj header::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(14,26,54,.2),rgba(14,26,54,.86) 46%),linear-gradient(104deg,var(--c1) 0 13%,var(--c2) 13% 21%,var(--c1) 21% 29%,var(--c2) 29% 37%,var(--c1) 37%)}.fj header>div{flex:1;min-width:0}.fj header b{display:block;font:800 23px/1.02 var(--tit);overflow-wrap:break-word}.fj .mrc-c{margin:0 0 -8px}.fj .mrc-c span{font-size:13px;color:var(--texto)}.fj header .nv{font-size:30px;font-style:normal;min-width:58px;padding:9px 0;justify-self:auto}
.fj dl{display:grid;grid-template-columns:1fr 1fr;gap:9px 14px;margin:0;padding:11px 16px 12px}.fj dt{font-size:12.5px;color:var(--texto2)}.fj dd{margin:1px 0 0;font:700 18px/1.1 var(--tit)}.fj>.btn{display:block;width:calc(100% - 40px);margin:0 20px 16px;min-height:46px;font:800 19px/1 var(--tit)}
@media(min-width:1000px) and (min-height:600px){.mc-p>h2:first-child{font-size:20px}.mc-duelo .dot{width:120px;height:136px}.mc-duelo b{font-size:32px}.fj header{min-height:130px;padding:18px 20px}.fj header b{font-size:30px}.fj dl{padding:18px 22px;gap:16px}.fj dd{font-size:22px}}
@media(max-height:480px){.fj dl .g{display:none}.fj header{min-height:74px;padding:8px 14px}.fj header .cam{width:66px;height:auto}.fj dl{gap:6px 14px;padding:8px 16px 9px}.fj dt{font-size:12px}.fj dd{font-size:17px}.fj>.btn{min-height:44px;margin-bottom:10px}.mrc-av{margin-bottom:7px;font-size:13px}.mrc-f{margin-bottom:8px}}
@media(max-width:760px){.tabs button{padding:0 11px}.seg button,.ec-seg button{padding:0 12px!important}.mc-sub{gap:8px}.mc-sub .mc-pasos button{padding:0 9px!important;font-size:13px}.mc-sub>span{white-space:nowrap;font-size:0}.mc-sub>span b{font-size:18px}.mc-sub>span .btn{font-size:13px;margin-left:8px;padding:0 12px}}
"""
i=s.index("</style>");s=s[:i]+css+s[i:]
open(f,'w').write(s);print('estilo ok')
