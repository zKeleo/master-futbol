// maquetas con los personajes de Nano Banana (23/12): La prueba, El debut y La decisión
function mqPrueba(){
  const m=S.mc,[a]=colores(S.teams[m.club]),L=[];while(L.length<8)L.push(canNace());const si=new Set([0,3]),v=6;L[v].j[2]='A';L[v].j[5]=47;L[v].j[6]=71;const c=L[v],[p,q]=[64,76],ti=(j,k)=>figPibe(j,k?a:'#93A3C0');
  return`<div class="ptd prb"><header class="pr-t"><div><h1>La prueba</h1><p>Vinieron ocho pibes. Te podés quedar con cuatro</p></div><span>Elegiste <b class="num">2</b> de 4</span>${mjBoton('x','Quedarme con estos')}</header>
<div class="pr-g"><section class="pr-c"><img src="per/fondo.webp" alt=""><i class="pr-p"></i><div>${L.map((c,j)=>`<button class="${si.has(j)?'si':''}${j===v?' mira':''}">${ti(j,si.has(j))}<span>${si.has(j)?MCI('<path d="M5 12.5l4.500 4.500L19 7.500"/>'):''}${esc(apellidoJ(c.j[0],c.j[3]))}</span></button>`).join('')}</div></section>
<section class="mc-p pr-i"><h2>El ojeador</h2><b class="pr-n">${esc(c.j[0])}</b><p>${PUESTO[c.j[2]]}, ${canEdad(c)} años, de ${esc(CAN_L.URU[1])}</p><div class="pr-d"><div><b class="num">${c.j[5]}</b><span>hoy</span></div><div><b class="num">${p} a ${q}</b><span>puede llegar</span></div></div><p class="pr-o">Encara siempre. Le falta físico.</p><button class="btn lleno">Elegirlo</button></section></div></div>`;
}
function mqDebut(){
  const m=S.mc,c=canNace(),j=c.j,ap=apellidoJ(j[0],j[3]);
  return`<div class="ptd dbt">${figDebut(0,m.club,34,ap,9)}<div class="de-t"><h1>${esc(j[0])}<br>debuta en Primera</h1><p>17 años, de ${esc(CAN_L.URU[1])}. Llegó al club en ${S.year-1}</p>${mjBoton('x','A la cancha')}</div></div>`;
}
function mqDecision(){
  const m=S.mc,c=canNace(),ap=apellidoJ(c.j[0],c.j[3]),op=(t,s)=>`<button class="dc-b"><b>${t}</b><span>${s}</span></button>`;
  return`<div class="ptd dcs"><section class="dc-e">${figOficina(m.club).replace('0 0 1344 756','96 0 1150 756').replace('slice','slice')}<footer><b>${esc(c.j[0])}</b><span>17 años. Jugó 2 partidos en 9 fechas</span></footer></section>
<section class="dc-d"><h1>${esc(ap)} quiere jugar más o salir a préstamo</h1><p>Vino con su representante y esperan una respuesta</p>${op('Le prometo minutos','Si no juega tres partidos en el mes, se enoja')}${op('Que salga a préstamo','Vuelve el año que viene, con más partidos encima')}${op('Que espere su momento','Se queda, pero se va a entrenar de mala gana')}</section></div>`;
}
