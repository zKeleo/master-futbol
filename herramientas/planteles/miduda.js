/* --- sobre el final, empatando, el ayudante te pregunta qué hacer ---
   Solo en Mi club, solo mirando el partido, una vez por partido, y solo si no le diste ya una orden al equipo (Atacar o Defender). p.du: 1 preguntando; g, c o i, lo que elegiste */
const DUDA={g:['A ganarlo',1,1.08,1.02],c:['Cuidar el punto',-1,.98,.92],i:['Seguir igual',0,1,1]};
function pvHayDuda(p){if(S.mj||p.du||p.ag>0||p.act||p.gm!==p.gr||p.vac.length&&p.cam)return false;const m=78+hash(p.h+p.a+S.se.fecha)%5;return p.min>=m&&p.min<=85;}
function pvPregunta(p){
  const d=pvFuerza(p)-S.teams[p.r].lv,q=90-p.min,Q=nombre(p.r),L=p.on.filter(Boolean),pi=pvCon(()=>L.reduce((s,k)=>s+pvPiernas(p,k),0)/Math.max(1,L.length)),f=`${q===1?'Queda':'Quedan'} ${['','uno','dos','tres','cuatro','cinco','seis','siete','ocho','nueve','diez','once','doce'][q]||q}`;
  if(p.vac.length)return`${f} y estamos con uno menos. ¿Aguantamos el empate?`;if(p.rr)return`${f} y ellos tienen uno menos. ¿Vamos por los tres?`;
  if(d<-6)return`${f} y le estamos empatando a ${Q}. ¿Cuidamos el punto?`;if(d>6)return`${f}. A ${Q} hay que ganarle. ¿Los mandamos arriba?`;
  if(pi<58)return`${f} y están fundidos. ¿Qué hacemos?`;return`${f} y está para cualquiera. ¿Qué hacemos?`;
}
function pvResponde(p,v){const o=DUDA[v];if(!o||p.du!==1)return;p.du=v;if(o[1])pvOrden(p,o[1]);p.pa=0;}
const pvDuEf=p=>{const o=DUDA[p.du];return o&&p.act===o[1]?[o[2],o[3]]:[1,1];}; // si después cambiás de idea, la charla ya no cuenta
// la misma franja de la previa, en el lugar de los botones de abajo
const vPvDuda=p=>`<footer class="pt-ay du"><i>${pvAyud()}</i><p>${esc(pvPregunta(p))}</p><div role="group" aria-label="Qué hacemos">${Object.keys(DUDA).map(k=>`<button data-act="pvDu" data-v="${k}">${DUDA[k][0]}</button>`).join('')}</div></footer>`;
