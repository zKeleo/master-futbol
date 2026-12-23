/* Mi jugador, Mi carrera: el camino por los clubes con una sola línea de nivel, y abajo una franja con quién sos, tus números y la selección */
(()=>{
const NV=[61,65,68,72,75,76,78,80,81],A0=2026,X=i=>(i+.5)/NV.length*100;
const TRA=()=>[[M.bos,2026,2028],[M.pen,2029,2031],[M.rac,2032,2034]];
const GANO={2030:'Uruguayo',2031:'Supercopa',2033:'Liga argentina',2034:'Copa Argentina'},VER=[0,3,6];
// la altura de cada nivel dentro del dibujo, de 0 (arriba) a 100
const Y=n=>100-(n-61)/20*100;
const copita=`<svg viewBox="0 0 20 22" aria-hidden="true"><path d="M5 4H2.200c0 4 1.500 6 4.300 6.300M15 4h2.800c0 4-1.500 6-4.300 6.300" fill="none" stroke="#D9A21F" stroke-width="1.700" stroke-linecap="round"/><path d="M4.800 2h10.400v5.500a5.200 5.200 0 0 1-10.400 0z" fill="#F2C230"/><path d="M10 2h5.200v5.500A5.200 5.200 0 0 1 10 12.700z" fill="#D9A21F"/><path d="M9 12h2v4H9z" fill="#D9A21F"/><path d="M5.500 16h9v4h-9z" fill="#F2C230"/></svg>`;
// la celeste: misma forma que las camisetas de los clubes, lisa
const celeste=w=>{const D='M17 6 L6 13 L11 25 L16 22.5 V46 H44 V22.5 L49 25 L54 13 L43 6 C40 10.5 35.5 12.5 30 12.5 S20 10.5 17 6Z';
return`<svg class="cam" width="${w}" height="${Math.round(w*.84)}" viewBox="3 4 54 45" aria-hidden="true"><path d="${D}" fill="#63B8E8"/><path d="M17 6C20 10.500 24.500 12.500 30 12.500S40 10.500 43 6L40.500 5C38 8.300 34.500 9.800 30 9.800S22 8.300 19.500 5Z" fill="#14203F"/><path d="${D}" fill="none" stroke="#F2F4F8" stroke-width="1.600" stroke-linejoin="round"/><text x="30" y="38" text-anchor="middle" style="font:800 20px/1 var(--tit)" fill="#fff" stroke="#0B1530" stroke-width="3.500" stroke-linejoin="round" paint-order="stroke">${M.n}</text></svg>`;};
__mj.carrera=()=>{
const pts=NV.map((n,i)=>`${X(i)} ${Y(n)}`),linea=`0 ${Y(60)} ${pts.join(' ')} 100 ${Y(81.5)}`;
return mjCab('carrera',{club:M.rac,sub:'2.º en Liga Profesional, fecha 14 de 32',bot:'Jugar la fecha 15'})+`<main class="ca">
<section class="ca-v" aria-label="Tu camino">${TRA().map(([t,d,h])=>`<div class="ca-t" style="--c:${colores(S.teams[t])[0]}">${camiseta(t,M.n,false,62)}<div><b>${dot(t)}<span>${esc(nombre(t))}</span></b><small class="num">${d} a ${h}</small></div></div>`).join('')}
<div class="ca-g"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polygon points="0 200 ${linea} 100 200" fill="#0B1530" opacity=".3"/><polyline points="${linea}" fill="none" stroke="#F2F4F8" stroke-width="2.500" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>
${NV.map((n,i)=>{const g=GANO[A0+i],u=i===NV.length-1;return`<div class="ca-n${g?' g':''}${u?' u':''}" style="left:${X(i)}%;top:${Y(n)}%">${g?`${copita}<span>${g.replace(' ','<br>')}</span>`:'<i></i>'}${u?mjNv(n):VER.includes(i)?`<b>${i?'':'<small>Nivel</small> '}${n}</b>`:''}</div>`;}).join('')}</div>
<div class="ca-e">${NV.map((_,i)=>`<span>${A0+i}</span>`).join('')}</div></section>
<section class="ca-b"><div class="ca-q"><i>${mjFig(M.cara,M.rac,0,{vb:'46 27 176 150'})}</i><div><b>${M.yo}</b><small>26 años, 9 temporadas</small></div></div>
<p class="ca-s">${[[287,'partidos'],[96,'goles'],[61,'asistencias'],[4,'títulos']].map(([n,x])=>`<span><b>${n}</b>${x}</span>`).join('')}</p>
<div class="ca-u">${celeste(50)}<div><b>Con Uruguay</b><small>22 partidos, 7 goles</small></div></div></section></main>`;};
})()
