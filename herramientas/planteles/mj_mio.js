/* Mi jugador: crear, la semana, la ficha y tu partido */
(()=>{
const LU=[['ARQ',50,93],['LD',84,75],['DFC',50,79],['LI',16,75],['MCD',50,64],['MC',50,50],['MCO',50,35],['ED',84,24],['EI',16,24],['DC',50,14]],PL=c=>'PDDDMMMAAA'[c];
// cancha parada: el arco rival arriba. q: {puesto: clase}
const cancha=(q,tocar)=>`<div class="mj-ca"><svg viewBox="0 0 160 220" preserveAspectRatio="none" aria-hidden="true">${[0,2,4,6].map(i=>`<rect y="${i*27.5}" width="160" height="27.5" fill="#1C6245"/>`).join('')}<g fill="none" stroke="#F2F4F8" stroke-opacity=".34" stroke-width="1.4"><path d="M6 6H154V214H6z M6 110H154 M42 6V38H118V6 M62 6V18H98V6 M42 214V182H118V214 M62 214V202H98V214"/></g></svg><i class="cc"></i>${LU.map(([n,x,y],i)=>{const k=q[n]||'';return`<${tocar?'button':'span'} class="mj-pu ${k}" style="left:${x}%;top:${y}%"${tocar?` aria-pressed="${k==='si'}"`:''}><b class="pu p${PL(i)}">${n}</b></${tocar?'button':'span'}>`;}).join('')}</div>`;
const flecha=(d,l,p)=>`<button class="mj-fl" style="${p}" aria-label="${l}">${MCI(d<0?'<path d="M15 5l-7 7 7 7"/>':'<path d="M9 5l7 7-7 7"/>')}</button>`;
__mj.crear=()=>mjTit('Tu futbolista','Arrancás a los 17, con todo por delante','Seguir')+`<main><div class="mj-cr">
<div class="mj-fo">${mjFig(0,null,19)}${flecha(-1,'Aspecto anterior','left:8px')}${flecha(1,'Otro aspecto','right:8px')}</div>
<div class="mj-da"><label>Nombre<input value="Mateo Silvera" spellcheck="false"></label><label>De dónde sos<select><option>Uruguay</option></select></label><div class="mj-do"><div><span>Pie hábil</span><div class="seg"><button aria-pressed="true">Derecho</button><button aria-pressed="false">Zurdo</button></div></div></div><div><span>Número</span><div class="mj-nu"><button aria-label="Número anterior">${MCI('<path d="M15 5l-7 7 7 7"/>')}</button><b class="num">19</b><button aria-label="Número siguiente">${MCI('<path d="M9 5l7 7-7 7"/>')}</button></div></div></div>
<div class="mj-dn"><span>Dónde jugás</span>${cancha({ED:'si'},true)}</div>
<div class="mj-es"><span>Extremo derecho, ¿cómo jugás?</span>${[['Veloz','Ganás en la carrera y llegás al fondo','Velocidad',1],['Habilidoso','Dejás rivales en el camino','Gambeta'],['Goleador','Cerrás hacia el medio y le pegás','Remate']].map(([n,d,c,s])=>`<button class="mj-op" aria-pressed="${!!s}"><b>${n}</b><em>${c}</em><small>${d}</small></button>`).join('')}</div>
</div></main>`;
const SEM=[['Definición','Sube tu remate','Cansa',1],['Velocidad','Sube tu pique','Cansa mucho'],['Con el técnico','Te tiene en cuenta','Cansa poco'],['Descansar','Recuperás piernas','No mejorás']];
__mj.semana=()=>mjCab('semana')+`<main><div class="mj-se">
<section class="mj-yo">${mjFig(0,M.bos,19,{vb:'0 26 270 290'})}<footer><div><b>Mateo Silvera</b><span>18 años, extremo</span></div>${mjNv(61)}</footer></section>
<section class="mc-p mj-px"><h2>Fecha 15, de local</h2><div class="mj-du"><div>${dot(M.bos)}<b>Boston River</b><small>6.º</small></div><em>vs.</em><div>${dot(M.wan)}<b>Wanderers</b><small>11.º</small></div></div><div class="mj-ti"><b>Vas de titular</b><span>Rodríguez, tu competencia, va al banco</span></div></section>
<section class="mc-p mj-tr"><h2>¿Qué hacés esta semana?</h2><div>${SEM.map(([n,a,b,s])=>`<button class="mj-op" aria-pressed="${!!s}"><b>${n}</b><small>${a}<br><i>${b}</i></small></button>`).join('')}</div></section>
<section class="mj-ms">${mjMed('Tus piernas',82,'Bien')}${mjMed('El técnico',74,'Confía en vos')}${mjMed('La hinchada',68,'Te quiere')}</section></div></main>`;
const CU=[['Velocidad',71,68],['Gambeta',66,64],['Remate',62,59],['Físico',58,57],['Pase',58,57],['Defensa',35,35]];
__mj.ficha=()=>mjCab('ficha')+`<main><div class="mj-fi">
<section class="mj-yo">${mjFig(0,M.bos,19,{vb:'0 36 270 280'})}<footer><div><b>Mateo Silvera</b><span>18 años, derecho</span></div></footer></section>
<section class="mc-p mj-cu"><h2>Tus cualidades</h2><p>Este año</p>${CU.map(([n,v,a])=>`<div class="mj-q"><span>${n}</span><i role="img" aria-label="${v} de 100"><u style="width:${a}%"></u>${v>a?`<s style="left:${a}%;width:${v-a}%"></s>`:''}</i><b class="num">${v}</b><small>${v>a?'+'+(v-a):''}</small></div>`).join('')}</section>
<div class="mj-de"><section class="mj-ni">${mjNv(61)}<div><b>Podés llegar a 82</b><span>Vale US$ 1,4 M</span></div></section>
<section class="mc-p mj-pt"><h2>Tu lugar</h2><div>${cancha({ED:'si',EI:'bien',DC:'bien',MCO:'mas'})}<ul><li><b>Extremo derecho</b>Tu puesto</li><li><b>Izquierdo o delantero</b>También rendís</li><li class="m"><b>Medio ofensivo</b>Te cuesta</li></ul></div></section></div>
<section class="mj-an"><h2>Este año</h2>${[['13','partidos'],['5','goles'],['3','asistencias'],['6,8','de nota']].map(([a,b])=>`<div><b class="num">${a}</b><span>${b}</span></div>`).join('')}</section></div></main>`;
const JU=[["22'",'Pase a Ramírez','La tiró afuera','no'],["41'",'Encaraste a Boggio','Te la sacó','ma'],["63'",'Encaraste y definiste','Gol tuyo','go'],["78'",'Pase a Bonfiglio','Gol de Bonfiglio','bi']];
const IC={go:'<circle cx="12" cy="12" r="8.500"/><path d="M12 8l3.500 2.600-1.300 4.100H9.800L8.500 10.600z"/>',bi:'<path d="M4 12.500l5 5L20 6.500"/>',ma:'<path d="M6 6l12 12M18 6L6 18"/>',no:'<path d="M4 20V6h16v14M4 11h16"/>'};
__mj.final=()=>`<div class="ptd mj-fn"><header class="pt-cab"><div class="acciones"><button class="btn prim">Seguir</button></div></header>${mjMarca(M.bos,M.nac,'2 - 1','Final')}<div class="mj-f3">
<section class="mj-yo">${mjFig(0,M.bos,19,{vb:'0 26 270 290'})}<footer><div><b>Silvera</b><span>La figura del partido</span></div><strong class="num">8,1</strong></footer></section>
<section class="mc-p"><h2>Tus jugadas</h2>${JU.map(([m,a,b,c])=>`<div class="mj-j ${c}"><b class="num">${m}</b>${ICO(IC[c],20)}<span>${a}<small>${b}</small></span></div>`).join('')}</section>
<section class="mc-p mj-ca2"><h2>Lo que te dejó</h2>${mjMed('El técnico',79,'Confía en vos',74)}${mjMed('La hinchada',76,'Ya corea tu nombre',68)}${mjMed('Tus piernas',51,'Cansado',82)}<p>Gambeta <b>66</b>, a un paso de subir</p></section></div></div>`;
})()
