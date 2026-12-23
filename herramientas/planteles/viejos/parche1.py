f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- estilos ----------
rep("@media(prefers-reduced-motion:reduce){.pt-hoja.entra,.pt-velo.entra{animation:none}}","""@media(prefers-reduced-motion:reduce){.pt-hoja.entra,.pt-velo.entra{animation:none}}
/* elegir paquete: lo primero que se ve en una partida nueva */
.bv-velo{position:absolute;inset:0;background:rgba(8,15,34,.62)}
.bv{position:relative;z-index:1;min-height:100vh;min-height:100dvh;padding:16px max(3vw,24px);display:grid;grid-template-columns:minmax(280px,360px) minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:center}
.bv-izq{display:flex;flex-direction:column;gap:12px}
.bv-marca{font:800 21px/1 var(--tit);color:var(--texto2);margin:0}
.bv h1{font:800 clamp(32px,4.4vw,50px)/.98 var(--tit);margin:0;text-wrap:balance}
.bv-izq>p{margin:0;font-size:14px;line-height:1.45;color:var(--texto2);max-width:38ch}
.bv .btn.prim{width:100%;min-height:58px;border-radius:14px;box-shadow:0 5px 0 #8FB22C;font-size:24px;display:flex;align-items:center;justify-content:center;gap:10px;margin-top:2px}
.bv .btn.prim:active{box-shadow:0 2px 0 #8FB22C;transform:translateY(3px)}
.bv .btn.sec{width:100%;min-height:48px;border-radius:14px;border-color:rgba(242,244,248,.45);background:rgba(14,26,54,.7);display:flex;align-items:center;justify-content:space-between;gap:12px;padding:0 16px;margin-top:5px}
.bv .btn.sec b{font:700 18px/1 var(--tit)}.bv .btn.sec span{font-size:12px;font-weight:400;color:var(--texto2)}
.bv-peso{font-size:12px;color:var(--texto2);text-align:center;margin-top:7px!important;max-width:none!important}
.bv-volver{align-self:flex-start;min-height:44px;border:0;background:none;color:var(--texto2);font-size:13px;cursor:pointer;text-decoration:underline;text-underline-offset:3px;padding:0 2px}
.bv-barra{height:14px;border-radius:7px;background:rgba(242,244,248,.16);overflow:hidden}
.bv-barra i{display:block;height:100%;background:var(--lima);border-radius:7px;transform-origin:left;transition:transform var(--normal) var(--salida)}
.bv-est{display:flex;justify-content:space-between;gap:12px;font-size:13px;color:var(--texto2)}.bv-est b{font:800 19px/1 var(--tit);color:var(--texto)}
.bv-error{background:rgba(255,107,94,.14);border-radius:12px;padding:10px 12px;font-size:13px;line-height:1.4;color:var(--texto)!important;max-width:none!important}
.bv-muro{display:flex;flex-direction:column;gap:clamp(7px,1.4vh,14px);align-items:center}
.bv-fila{display:flex;gap:clamp(9px,1.5vw,18px)}
.bv-esc{width:clamp(38px,5.6vw,70px);aspect-ratio:46/54;display:block;transition:opacity var(--normal) var(--salida)}
.bv-esc svg,.bv-esc img{display:block;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 3px 5px rgba(0,0,0,.45))}
.bv-esc.falta{opacity:.2}
.bv-esc.llega{animation:bvLlega 260ms var(--salida) backwards}
@keyframes bvLlega{from{opacity:0;transform:scale(.8)}}
@media(max-width:640px){.bv{grid-template-columns:minmax(0,1fr)}.bv-muro{order:-1}}""")
# ---------- clubes inventados ----------
rep("// el paquete con el que arranca una partida nueva y con el que se completan partidas viejas","""/* ---------- jugar sin paquete: clubes inventados, distintos en cada partida ----------
   Misma forma que un paquete: diez países, sus divisiones y las tres copas. Nombres, colores y niveles salen al azar;
   si un nombre coincide con el de un club que existe, se descarta. */
const LUGARES={
URU:'Arroyo Seco,Punta Gorda,Paso Molino,Las Acacias,Piedras Blancas,Sayago,Peñarol Viejo,Palermo,Pocitos,La Teja,Salto,Rivera,Mercedes,Minas,Rocha,Durazno,Florida,Trinidad,Treinta y Tres,Melo,San José,Fray Bentos,Young,Carmelo,Piriápolis,Dolores',
ARG:'Mataderos,Flores,Boedo,Caballito,Saavedra,Olivos,Morón Sur,Ituzaingó,Ezeiza,Pilar,Luján,Zárate,Pergamino,Junín,Azul,Tandil,Necochea,Bahía,Neuquén,Bariloche,Salta,Jujuy,Catamarca,La Rioja,San Luis,Río Cuarto,Villa María,Rafaela,Reconquista,Paraná,Concordia,Posadas,Resistencia,Formosa,Esquel,Trelew,Mercedes,Chivilcoy,Olavarría,Balcarce,Dolores,Campana,Escobar,Tigre Norte,Quequén,Goya,Oberá,Orán,Tafí,San Rafael',
BRA:'Campinas,Santo Amaro,Niterói,Petrópolis,Uberaba,Juiz de Fora,Ouro Preto,Londrina,Maringá,Cascavel,Blumenau,Joinville,Pelotas,Caxias,Santa Maria,Vitória da Serra,Ilhéus,Feira,Aracaju,Maceió,Olinda,Caruaru,Natal,Mossoró,Sobral,Teresina,São Luís,Belém,Santarém,Manaus,Porto Velho,Rio Branco,Cuiabá Norte,Dourados,Campo Grande,Anápolis,Palmas,Brasília,Sorocaba,Bauru,Franca,Marília',
PAR:'Sajonia,Trinidad,Barrio Obrero,Lambaré,Fernando,Capiatá Norte,Itá,Villarrica,Encarnación,Concepción,Pilar,Caacupé,Areguá,Ypacaraí,Coronel Oviedo,Caazapá,Hernandarias,Presidente Franco',
CHI:'Arica,Iquique,Tocopilla,Calama,Copiapó,Vallenar,Ovalle,Quillota,San Antonio,Melipilla,Talagante,Rancagua,Curicó,Talca,Linares,Chillán,Los Ángeles,Angol,Temuco,Valdivia,Osorno,Castro,Coyhaique,Punta Arenas',
COL:'Usaquén,Chapinero,Tunja,Sogamoso,Girardot,Ibagué,Neiva,Popayán,Pasto,Buga,Palmira,Tuluá,Armenia,Pereira,Manizales,Rionegro,Envigado Sur,Montería,Sincelejo,Cartagena,Riohacha,Valledupar,Cúcuta,Villavicencio,Yopal,Florencia',
ECU:'Ibarra,Otavalo,Latacunga,Riobamba,Guaranda,Babahoyo,Quevedo,Milagro,Durán,Machala,Loja,Zamora,Azogues,Manta,Portoviejo,Chone,Esmeraldas,Tulcán,Salinas,Puyo',
PER:'Tumbes,Piura,Chiclayo,Cajamarca,Trujillo,Chimbote,Huaraz,Barranco,Callao Norte,Surco,Ica,Pisco,Ayacucho,Abancay,Puno,Juliaca,Tacna,Moquegua,Ilo,Tarapoto,Iquitos,Pucallpa,Huánuco,Jauja',
BOL:'Miraflores,Sopocachi,El Alto,Oruro,Uyuni,Tupiza,Tarija,Villazón,Yacuiba,Camiri,Montero,Warnes,Trinidad,Riberalta,Cobija,Quillacollo,Sacaba,Punata,Llallagua,Viacha',
VEN:'Petare,Chacao,Los Teques,Maracay,La Victoria,Valencia,Puerto Cabello,Barquisimeto,Carora,Coro,Punto Fijo,Maracaibo,Cabimas,Valera,Mérida,San Cristóbal,Barinas,Guanare,Calabozo,Cumaná'};
const MOLDES_ES=['Atlético {}','Deportivo {}','{} FC','Sportivo {}','Unión {}','Juventud de {}','Racing de {}','Estrella de {}','Ferroviario de {}','Independencia de {}','{} Central','Progreso de {}','Real {}','Academia {}'];
const MOLDES_PT=['{} EC','{} FC','Atlético {}','Esporte {}','União {}','Operário de {}','Ferroviário de {}','Estrela de {}','Guarani de {}','Real {}'];
const TINTAS=['#c8102e','#1f3f91','#1d7a3e','#f2c200','#1c1c1c','#ffffff','#7fc4ea','#5b2d8e','#e8641b','#7a1e3a','#0f6b3a','#0b2a5c'];
function packInventado(){
  const base=PACK_BASE,reales=new Set(base.equipos.map(t=>t.n.toLowerCase())),al=a=>a[Math.floor(Math.random()*a.length)];
  const pk={formato:'master-futbol-pack',version:1,nombre:'Clubes inventados',autor:'Master Fútbol',descripcion:'Clubes, colores y niveles al azar.',anio:base.anio,paises:{...base.paises},equipos:[],competiciones:[],clasicos:[]};
  const usados=new Set(),bolsas={};let n=1;
  const nuevo=p=>{
    const M=p==='BRA'?MOLDES_PT:MOLDES_ES;
    for(let k=0;k<200;k++){
      if(!bolsas[p]||!bolsas[p].length)bolsas[p]=shuffle(LUGARES[p].split(','));
      const nm=al(M).replace('{}',bolsas[p].pop()),c=nm.toLowerCase();
      if(!usados.has(p+c)&&!reales.has(c)){usados.add(p+c);return nm;}
    }
    return'Club '+n;
  };
  for(const c of base.competiciones){
    if(c.type!=='liga'){const d=clone(c);if(d.id==='reducido')d.name='Reducido por el ascenso';pk.competiciones.push(d);continue;}
    // los niveles de la división se reparten al azar entre los clubes nuevos: cada partida tiene otros grandes
    const nv=c.teams.map(id=>base.equipos.find(t=>t.id===id).lv).sort((a,b)=>b-a);
    const ids=nv.map(lv=>{const id='t'+n++,c1=al(TINTAS);let c2=al(TINTAS);while(c2===c1)c2=al(TINTAS);
      pk.equipos.push({id,n:nuevo(c.p),p:c.p,lv:Math.max(1,Math.min(99,Math.round(lv+(Math.random()*4-2)))),c1,c2});return id;});
    pk.competiciones.push({...clone(c),teams:ids});
    // un clásico por división de primera: los dos más fuertes
    if(c.tier===1)pk.clasicos.push([ids[0],ids[1],c.p==='BRA'?'Grande clássico':'Superclásico']);
  }
  return pk;
}

// el paquete con el que arranca una partida nueva y con el que se completan partidas viejas""")
rep("function inicial(){return estadoDesdePack(packPorDefecto());}","""// primera vez: detrás de la pantalla de elegir paquete hay una partida con clubes inventados, que se usa si no se baja nada
function inicial(){const s=estadoDesdePack(packInventado());s.sinElegir=true;return s;}""")
# ---------- pantalla ----------
rep("function usarMiPais(){","""/* ---------- elegir paquete ---------- */
const PAQUETES='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';
const PAQUETE={archivo:'sudamerica.json',bytes:1406076,clubes:232,paises:10};
// el muro: colores de camiseta y dibujo (l lisa, f franjas, b banda, m mitades, h horizontales)
const MURO=[['#f2c200','#1c1c1c','f'],['#ffffff','#1f3f91','l'],['#ffffff','#d0102e','b'],['#0b3d91','#f2c200','h'],['#d0102e','#1c1c1c','h'],['#0f6b3a','#ffffff','l'],['#7fc4ea','#ffffff','f'],['#ffffff','#1c1c1c','f'],
['#5b2d8e','#ffffff','l'],['#d0102e','#ffffff','f'],['#1c1c1c','#ffffff','m'],['#1f3f91','#d0102e','f'],['#f2c200','#1f3f91','l'],['#1d7a3e','#ffffff','m'],['#ffffff','#7fc4ea','b'],
['#1f3f91','#ffffff','m'],['#c8102e','#ffffff','l'],['#1c1c1c','#f2c200','b'],['#ffffff','#1d7a3e','h'],['#7a1e3a','#0f6b3a','f'],['#7fc4ea','#1c1c1c','l'],['#e8641b','#1c1c1c','m'],['#1f3f91','#f2c200','b'],
['#1d7a3e','#1c1c1c','f'],['#ffffff','#5b2d8e','m'],['#f2c200','#c8102e','b'],['#c8102e','#1f3f91','m'],['#0b2a5c','#ffffff','b'],['#ffffff','#c8102e','h'],['#1c1c1c','#c8102e','f']];
const FILAS_MURO=[8,7,8,7];
function escudoMuro([a,b,k],i){
  const dib={l:'',f:'<path d="M12 0h7v54h-7zM27 0h7v54h-7z"/>',b:'<path d="M0 6L10 0 46 40 40 50z"/>',m:'<path d="M23 0h23v54H23z"/>',h:'<path d="M0 12h46v8H0zM0 29h46v8H0z"/>'}[k];
  const P='M3 5C10 5 17 4 23 1c6 3 13 4 20 4v22c0 13-9 21-20 26C12 48 3 40 3 27z';
  return`<svg viewBox="0 0 46 54" aria-hidden="true"><clipPath id="bv${i}"><path d="${P}"/></clipPath><g clip-path="url(#bv${i})"><rect width="46" height="54" fill="${a}"/><g fill="${b}">${dib}</g></g><path d="${P}" fill="none" stroke="#F2F4F8" stroke-width="2.4"/></svg>`;
}
function vBienvenida(){
  const B=ui.bv||(ui.bv={fase:'oferta',p:0}),n=MURO.length,on=B.fase==='bajando'?Math.floor(B.p*n):n;
  const reales=B.fase==='listo'?B.reales:null;
  let i=0;const muro=FILAS_MURO.map(k=>`<div class="bv-fila">${Array.from({length:k},()=>{const j=i++,r=reales&&reales[j];return`<span class="bv-esc${j>=on?' falta':''}${r?' llega':''}"${r?` style="animation-delay:${j*18}ms"`:''}>${r?`<img src="${esc(r)}" alt="">`:escudoMuro(MURO[j],j)}</span>`;}).join('')}</div>`).join('');
  const mb=b=>(b/1048576).toFixed(1).replace('.',','),Q=ui.bvInfo||PAQUETE;
  const sin=`<button class="btn sec" data-act="bvSin"><b>Jugar sin paquete</b><span>Con clubes inventados</span></button>`;
  const cont={
    oferta:()=>`<h1>Sudamérica, con sus clubes de verdad</h1><p>${Q.clubes} clubes de ${Q.paises} países, con sus escudos, sus ligas, sus copas y sus clásicos.</p>
<div><button class="btn prim" data-act="bvBajar">${ICO('<path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/>',26)}Descargar el paquete</button><p class="bv-peso">Pesa ${mb(Q.bytes)} MB y se baja una sola vez</p></div>${sin}`,
    bajando:()=>`<h1>Bajando Sudamérica</h1><p>Cuando termine elegís tu país y empezás a jugar, aunque te quedes sin internet.</p>
<div class="bv-barra" role="progressbar" aria-label="Descarga del paquete" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${Math.round(B.p*100)}"><i style="transform:scaleX(${B.p})"></i></div><div class="bv-est"><span class="num" id="bvMb">${mb(B.p*Q.bytes)} de ${mb(Q.bytes)} MB</span><b class="num" id="bvPct">${Math.round(B.p*100)} %</b></div><button class="bv-volver" data-act="bvCancelar">Cancelar</button>`,
    listo:()=>`<h1>Ya están todos</h1><p>${Q.clubes} clubes guardados en tu celular.</p>`,
    error:()=>`<h1>No se pudo bajar</h1><p class="bv-error" role="alert">${esc(B.err||'Se cortó la conexión.')} Revisá que tengas internet y probá de nuevo.</p>
<button class="btn prim" data-act="bvBajar">Probar de nuevo</button>${sin}`}[B.fase]();
  return`<div class="inicio">${escenaEstadio()}<div class="bv-velo"></div><main class="bv"><section class="bv-izq"><p class="bv-marca">Master Fútbol</p>${cont}${!S.sinElegir&&B.fase!=='bajando'&&B.fase!=='listo'?'<button class="bv-volver" data-act="bvVolver">Volver a mi partida</button>':''}</section><div class="bv-muro" aria-hidden="true">${muro}</div></main></div>`;
}
const enBienvenida=()=>!!S&&(S.sinElegir||!!ui.cambiaPack);
// mientras baja solo se tocan la barra, los números y los escudos: no se vuelve a dibujar el estadio
function bvAvance(){
  const B=ui.bv,Q=ui.bvInfo||PAQUETE,i=$('.bv-barra i');if(!i)return;
  const mb=b=>(b/1048576).toFixed(1).replace('.',',');
  i.style.transform=`scaleX(${B.p})`;i.parentNode.setAttribute('aria-valuenow',Math.round(B.p*100));
  $('#bvMb').textContent=`${mb(B.p*Q.bytes)} de ${mb(Q.bytes)} MB`;$('#bvPct').textContent=Math.round(B.p*100)+' %';
  const on=Math.floor(B.p*MURO.length);document.querySelectorAll('.bv-esc').forEach((e,j)=>e.classList.toggle('falta',j>=on));
}
let bvCorte=null;
// datos del paquete (peso y cantidad de clubes) desde el repositorio de paquetes: así se actualiza sin tocar el juego
async function bvPreguntar(){
  if(ui.bvInfo||ui.bvPregunto)return;ui.bvPregunto=true;
  try{const r=await fetch(PAQUETES+'paquetes.json',{cache:'no-cache'});if(!r.ok)return;const x=(await r.json()).paquetes[0];
    if(x&&/^[\\w.-]+\\.json$/.test(x.archivo)&&+x.bytes>0&&+x.clubes>0&&+x.paises>0){ui.bvInfo={archivo:x.archivo,bytes:+x.bytes,clubes:+x.clubes,paises:+x.paises};if(enBienvenida()&&(!ui.bv||ui.bv.fase==='oferta')&&ui.tab==='inicio')render();}
  }catch(e){}
}
async function bvBajar(){
  const Q=ui.bvInfo||PAQUETE,corte=bvCorte=new AbortController();
  ui.bv={fase:'bajando',p:0};render();
  let pk;
  try{
    const r=await fetch(PAQUETES+Q.archivo,{cache:'no-cache',signal:corte.signal});
    if(!r.ok)throw new Error(`El sitio de los paquetes respondió con un error (${r.status}).`);
    const partes=[];let van=0;
    if(r.body&&r.body.getReader){const L=r.body.getReader();for(;;){const{done,value}=await L.read();if(done)break;partes.push(value);van+=value.length;ui.bv.p=Math.min(.99,van/Q.bytes);bvAvance();}}
    else partes.push(await r.arrayBuffer());
    pk=JSON.parse(await new Blob(partes).text());
    const err=validarPack(pk);if(err.length)throw new Error('El paquete llegó con errores.');
  }catch(e){
    if(corte.signal.aborted)return;
    ui.bv={fase:'error',err:e instanceof TypeError?'Se cortó la conexión.':e instanceof SyntaxError?'El paquete llegó incompleto.':e.message};return render();
  }
  if(corte.signal.aborted)return;
  // los escudos de colores pasan a ser los de verdad y se sigue con la elección del país
  const mejores=pk.equipos.filter(t=>/^data:image\\//.test(t.escudo||'')).sort((a,b)=>b.lv-a.lv),porPais={};
  const sel=mejores.filter(t=>(porPais[t.p]=(porPais[t.p]||0)+1)<=3).slice(0,MURO.length).map(t=>t.escudo);
  ui.bv={fase:'listo',p:1,reales:sel};render();
  await new Promise(ok=>setTimeout(ok,reduceMov()?500:1700));
  aplicarPack(pk);bvTermina();
}
function bvTermina(){ui.bv=null;ui.cambiaPack=false;ui.elige=null;delete S.sinElegir;S.miPais=null;ajustarUi();ui.tab='inicio';guardarYa();render();}
function usarMiPais(){""")
rep("""function vInicio(){
""","""function vInicio(){
  if(enBienvenida()){setTimeout(bvPreguntar);return vBienvenida();}
""")
rep("""<button data-act="tab" data-v="armado">Cambiar paquete</button>""","""<button data-act="cambiarPack">Cambiar paquete</button>""")
rep("""  <div class="acciones"><button class="btn" data-act="packArchivo">""","""  <div class="acciones"><button class="btn" data-act="cambiarPack">Elegir paquete</button><button class="btn" data-act="packArchivo">""")
rep("""    case'reset':return confirmar('reset',()=>{S=inicial();armarTemporada();guardarYa();ui.rev=null;ui.tab='temporada';ajustarUi();});""",
"""    case'reset':return confirmar('reset',()=>{S=inicial();armarTemporada();guardarYa();ui.rev=null;ui.bv=null;ui.tab='inicio';ajustarUi();render();});
    case'cambiarPack':ui.cambiaPack=true;ui.bv=null;ui.panel=null;ui.tab='inicio';break;
    case'bvVolver':ui.cambiaPack=false;ui.bv=null;break;
    case'bvCancelar':if(bvCorte)bvCorte.abort();ui.bv=null;break;
    case'bvBajar':if(!S.sinElegir&&!confirm('Vas a empezar una partida nueva y la actual se pierde. Si la querés conservar, guardala antes en un archivo desde Armado.'))return;bvBajar();return;
    case'bvSin':if(!S.sinElegir){if(!confirm('Vas a empezar una partida nueva y la actual se pierde. Si la querés conservar, guardala antes en un archivo desde Armado.'))return;aplicarPack(packInventado());}bvTermina();return;""")
open(f,'w').write(s)
