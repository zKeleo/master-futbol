// maquetas de Mi jugador con las ideas de Nano Banana del 23/12: la prensa, las eliminatorias y el Mundial (grupos y llaves)
const sN=p=>esc(slN(p)),sCam=(p,w)=>{const[a,b]=SEL_COL[p],D='M17 6 L6 13 L11 25 L16 22.5 V46 H44 V22.5 L49 25 L54 13 L43 6 C40 10.5 35.5 12.5 30 12.5 S20 10.5 17 6Z',k='sc'+p;return`<svg class="s-cam" viewBox="4 4 52 44" aria-hidden="true"><defs><clipPath id="${k}"><path d="${D}"/></clipPath></defs><path d="${D}" fill="${a}"/><g clip-path="url(#${k})">${SEL_RAYAS.has(p)?[8,17.5,27.5,37.5,47].map(x=>`<rect x="${x}" width="5" height="50" fill="${b}"/>`).join(''):''}<path d="M5 9.500L9.500 26.500L12.500 25.500L8 8ZM55 9.500L50.500 26.500L47.500 25.500L52 8Z" fill="${b}"/><path d="M16 22V47H21C18.500 38 18.500 30 20 20ZM44 22V47H40C42 38 42 30 40.500 20Z" fill="#000" opacity=".13"/></g><path d="M17 6C20 10.500 24.500 12.500 30 12.500S40 10.500 43 6L40.200 5C37.500 8.500 34 9.800 30 9.800S22.500 8.500 19.800 5Z" fill="${b}"/></svg>`;};
const sCab=(t,s,de)=>`<header class="s-cab">${CASA_BTN('x','','Volver')}${sCam('URU')}<div><h1>${t}</h1><p>${s}</p></div>${de||''}</header>`;
function mqPrensa(){
  const op=(t,s)=>`<button class="dc-b"><b>${t}</b><span>${s}</span></button>`;
  return`<div class="ptd dcs prn"><section class="dc-e">${figPrensa(S.mc.club)}<footer><b>Mateo Silvera</b><span>Conferencia después del clásico</span></footer></section>
<section class="dc-d"><h1>¿Por qué saliste en el entretiempo?</h1><p>Perdieron 2 a 0 y vos jugaste 45 minutos</p>${op('Fue decisión del técnico y la respeto','El técnico, contento')}${op('Quería seguir jugando','La hinchada, contenta. El técnico, no tanto')}${op('No tengo nada que decir','No cambia nada')}</section></div>`;
}
function mqElim(){
  const T=[['ARG',14,26],['BRA',11,22],['COL',6,20],['ECU',4,19],['PAR',1,18],['VEN',-1,17],['URU',0,15],['CHI',-5,13],['PER',-12,9],['BOL',-18,7]],dg=n=>n>0?'+'+n:n<0?'−'+-n:0;
  return`<div class="ptd s-p">${sCab('Eliminatorias','Fecha 13 de 18. Rumbo al Mundial 2030',mjBoton('x','Ir con la selección'))}
<div class="s-2"><section class="mc-p s-pr"><h2>Jueves, de local</h2><div class="s-vs"><div>${sCam('URU')}<b>Uruguay</b><small>7.º, 15 puntos</small></div><i>vs.</i><div>${sCam('COL')}<b>Colombia</b><small>3.º, 20 puntos</small></div></div><p class="s-av"><b>A 2 puntos de clasificar</b><span>Hoy irías al repechaje</span></p></section>
<section class="mc-p s-t"><div class="s-f enc"><span></span><span>Selección</span><span>PJ</span><span>Dif</span><span>Pts</span></div>${T.map(([p,d,u],i)=>`<div class="s-f${p==='URU'?' yo':''}${i===5?' co':i===6?' re':''}"><em class="${i<6?'cl':i===6?'rp':''}">${i+1}</em><span>${bandera(p)}<b>${sN(p)}</b></span><span>12</span><span>${dg(d)}</span><strong>${u}</strong></div>`).join('')}<p class="s-le"><i class="cl"></i>Van al Mundial<i class="rp"></i>Repechaje</p></section></div></div>`;
}
const MU_G={A:'NED ECU SWE QAT',B:'ENG USA IRN WAL',C:'ARG POL MEX KSA',D:'FRA AUS DEN TUN',E:'ESP GER CRC NZL',F:'BEL CRO MAR CAN',G:'JPN URU SUI GHA',H:'POR KOR NGA SRB',I:'ITA CMR CZE PAN',J:'BRA NOR EGY JAM',K:'COL TUR ALG UZB',L:'SEN AUT PAR IRQ'};
function mqGrupos(){
  const T=[['JPN',3,6],['URU',1,4],['SUI',-1,1],['GHA',-3,0]],dg=n=>n>0?'+'+n:n<0?'−'+-n:0;
  return`<div class="ptd s-p mun">${sCab('Mundial 2030','Uruguay, grupo G. Última fecha',mjBoton('x','Jugar contra Japón'))}
<div class="s-2 g"><section class="mc-p s-t"><h2>Grupo G</h2><div class="s-f enc"><span></span><span></span><span>PJ</span><span>Dif</span><span>Pts</span></div>${T.map(([p,d,u],i)=>`<div class="s-f${p==='URU'?' yo':''}${i===1?' co':''}"><em class="${i<2?'cl':''}">${i+1}</em><span>${bandera(p)}<b>${sN(p)}</b></span><span>2</span><span>${dg(d)}</span><strong>${u}</strong></div>`).join('')}
<div class="s-pa">${[['SUI','1 a 1','Empataste con Suiza'],['GHA','2 a 1','Le ganaste a Ghana']].map(([p,r,t])=>`<div>${bandera(p)}<span>${t}</span><b class="num">${r}</b></div>`).join('')}<div class="ho">${bandera('JPN')}<span>Hoy, contra Japón</span><b>Con un empate pasás</b></div></div></section>
<section class="s-gr">${Object.entries(MU_G).map(([g,l])=>`<div class="${g==='G'?'yo':''}"><b>${g}</b>${l.split(' ').map((p,i)=>`<span class="${i>1?'no':''}">${bandera(p)}<small>${p}</small></span>`).join('')}</div>`).join('')}</section></div></div>`;
}
function mqLlaves(){
  const O=[[['NED',2],['USA',1]],[['ARG',2],['AUS',0]],[['JPN',1,2],['CRO',1,4]],[['BRA',4],['KOR',1]],[['ENG',3],['SEN',0]],[['FRA',3],['POL',1]],[['MAR',0,3],['ESP',0,0]],[['URU',2],['SUI',0]]];
  const ga=([a,b])=>(a[2]!=null?a[2]>b[2]:a[1]>b[1])?0:1,fi=(p,r,g,x='')=>p?`<div class="s-ll${g?' gn':''}${p==='URU'?' yo':''}${x}">${bandera(p)}<b>${sN(p)}</b>${r?`<em>${r}</em>`:''}</div>`:'<div class="s-ll va"></div>';
  const ca=(m)=>{const g=ga(m);return`<div class="s-ca">${m.map((q,i)=>fi(q[0],q[1]+(q[2]!=null?`<sup>${q[2]}</sup>`:''),i===g)).join('')}</div>`;},cu=(a,b)=>`<div class="s-ca${b[ga(b)][0]==='URU'?' mia':''}">${fi(a[ga(a)][0])}${fi(b[ga(b)][0])}</div>`,va='<div class="s-ca">'+fi()+fi()+'</div>';
  const co=(t,c,h)=>`<div class="s-co ${c}"><h3>${t}</h3><div>${h}</div></div>`,lad=(L,d)=>{const r=[co('Octavos','o'+d,L.map(ca).join('')),co('Cuartos','c'+d,cu(L[0],L[1])+cu(L[2],L[3])),co('Semis','m'+d,va)];return(d?r.reverse():r).join('');};
  return`<div class="ptd s-p mun">${sCab('Mundial 2030','Uruguay, en cuartos de final')}
<div class="s-lz">${lad(O.slice(0,4),'')}<div class="s-fi">${LL_COPA}<b>Final</b><small>Domingo 21 de julio</small>${mjBoton('x','Jugar los cuartos')}</div>${lad(O.slice(4),' d')}</div></div>`;
}
