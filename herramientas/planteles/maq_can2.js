// maquetas: La reserva y Los convocados (ideas de Nano Banana del 23/12, armadas con las piezas del juego)
const mqPu=j=>{const p=+puDe(j)[0];return`<span class="pu p${PU_L(p)}">${PUS[p][0]}</span>`;};
function mqReserva(){
  const m=S.mc,L=m.can.slice().sort((a,b)=>b.j[5]-a.j[5]),x=L[0],r=ligas().find(l=>l.id==='uru1').teams.filter(t=>t!==m.club)[4],no=[8.2,7.1,6.8,6.4,5.9,5.6],fl=[1,1,0,1,0,-1];
  const fo=['G','G','E','P','G'];
  return`<div class="mc-sub"><div class="seg mc-pasos"><button aria-pressed="true">La reserva</button><button aria-pressed="false">Ojeadores</button><button aria-pressed="false">Salieron de acá</button></div><span>${L.length} juveniles</span></div>
<div class="rs"><section class="mc-p rs-p"><h2>Fecha ${S.se.fecha}</h2><div class="rs-m">${dot(m.club)}<b class="num">3 - 1</b>${dot(r)}</div><p class="rs-g">${esc(apellidoJ(x.j[0],x.j[3]))} 2, ${esc(apellidoJ(L[2].j[0],L[2].j[3]))}</p><div class="rs-f"><span>Vienen</span><span class="mc-fo">${fo.map(q=>`<i class="${q}">${q}</i>`).join('')}</span></div>
<div class="rs-l"><div><b>${esc(x.j[0])}</b><small>Está para Primera</small></div><button class="btn lleno">Subirlo</button></div></section>
<section class="mc-p rs-t"><div class="rs-r enc"><span></span><span>Juvenil</span><span>Nota</span><span>Hoy</span><span>Techo</span></div>${L.map((c,i)=>{const[p,q]=canRango(c),n=no[i]||6,f=fl[i]||0;return`<button class="rs-r">${mqPu(c.j)}<span class="no"><b>${esc(c.j[0])}</b><small class="${i===1?'sb':i===3?'bj':''}">${canEdad(c)} años${i===0?'':i===1?'. Listo para debutar':i===3?'. Sin contrato':''}</small></span><span class="nt num">${n.toFixed(1).replace('.',',')}<i class="${f>0?'s':f<0?'b':''}">${f>0?'▲':f<0?'▼':''}</i></span><em class="nv ${nvC(c.j[5])}">${c.j[5]}</em><span class="te">${p} a ${q}</span></button>`;}).join('')}</section></div>`;
}
function mqConv(){
  const m=S.mc,sl=mcSlots(m.f),fu=mcL().filter(j=>!m.on.includes(jk(j))).sort((a,b)=>b[5]-a[5]),ar=fu.filter(j=>j[2]==='P')[0],les=fu[5],sus=fu[9];
  const dis=fu.filter(j=>j!==les&&j!==sus&&j!==ar),pibe=fu.find(j=>canDeAca(jk(j))),B=[ar,...dis.filter(j=>j!==pibe).slice(0,10),pibe],A=[les,sus,...fu.filter(j=>!B.includes(j)&&j!==les&&j!==sus)];
  const cor=(j)=>jugNom(j,mcEn(jk(j))<68);
  const ju=sl.map(([p,x,y,pu],i)=>{const k=m.on[i],j=k&&mcJ(k);return`<button class="ju" style="left:${x}%;top:${y}%">${j?camiseta(m.club,j[1]||'',j[2]==='P',38)+cor(j)+jugNv(Math.round(mcRinde(j,pu!=null?pu:p))):''}</button>`;}).join('');
  const sel=B[3],s2=A[2];
  return`<div class="mc-sub"><div class="seg mc-pasos"><button aria-pressed="true">Los convocados</button><button aria-pressed="false">Cómo jugamos</button><button aria-pressed="false">Roles</button><button aria-pressed="false">Pelota quieta</button></div><button class="btn chico cv-f">${m.f} ${MCI('<path d="M6 9l6 6 6-6"/>')}</button><button class="btn chico">Que la arme<span class="cv-l"> el ayudante</span></button></div>
<div class="cv"><div class="cancha">${CANCHA}${ju}</div><div class="cv-d"><section class="mc-p cv-b"><h2>Al banco</h2><p class="cv-de">De tu cantera</p><div class="cv-j">${B.map(j=>`<button class="${j===sel?'sel':''}${j===pibe?' pibe':''}">${camiseta(m.club,j[1]||'',j[2]==='P',27)}${jugNv(j[5])}${cor(j)}</button>`).join('')}</div></section>
<section class="cv-a"><h2>Se quedan afuera</h2><div>${A.map(j=>`<button class="${j===les||j===sus?'no':''}">${esc(apellidoJ(j[0],j[3]))} ${j===les?'<small class="bj">Lesionado</small>':j===sus?'<small class="bj">Suspendido</small>':`<b class="num">${j[5]}</b>`}</button>`).join('')}</div></section></div></div>`;
}
