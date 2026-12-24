/* ---------- lo que pone el técnico ----------
   Solo en Mi club. Todo es optativo: el que no toca nada juega como siempre.
   1. El lado: p.la = 1 izquierda, 2 medio, 3 derecha (0, como siempre). Vale según tus jugadores de ese lado contra los de ellos (p.zr, medido al empezar).
   2. La formación: gente en el medio, y cuántos defensas quedan contra los delanteros (pvForma).
   3. La idea contra la del rival: el cruce pesa el doble que antes (parche_tecnico.py).
   4. El entretiempo: la charla (p.ch) y cambiar idea (p.es) o formación (pvArma) solo para este partido.
   Medido con mide_tecnico.py. */
const TEC_L=['','la izquierda','el medio','la derecha'],TEC_SU=['','por su derecha','por el medio','por su izquierda'],pvCarril=y=>y<34?0:y>66?2:1;
// lo que tiene el rival en cada carril, visto desde tu ataque: tu izquierda va contra su derecha
function pvZonaR(p){const sl=mcSlots(p.rf),a=[0,0,0],w=[0,0,0];p.ri.on.forEach((o,i)=>{const s=sl[i],k=s&&{D:1,M:.5}[s[0]];if(!k)return;const c=2-pvCarril(s[2]);a[c]+=o.j[5]*k;w[c]+=k;});const t=w.reduce((x,y)=>x+y,0),m=a.reduce((x,y)=>x+y,0)/(t||1);return a.map((v,i)=>+(w[i]?v/w[i]-m:0).toFixed(1));}
function pvLado(p){ // cuánto conviene cada lado: positivo, por ahí se puede
  const z=p.zr=p.zr||pvZonaR(p),sl=mcSlots(p.fo),a=[0,0,0],w=[0,0,0];p.on.forEach((k,i)=>{const s=sl[i],q=k&&p.r0[i]!=null&&{A:1,M:.6,D:.25}[s[0]];if(!q)return;const c=pvCarril(s[2]);a[c]+=(p.r0[i]-enCae(p,k))*q;w[c]+=q;});
  const t=w.reduce((x,y)=>x+y,0),m=a.reduce((x,y)=>x+y,0)/(t||1),e=a.map((v,i)=>(w[i]?v/w[i]-m:-4)*.6-z[i]),n=(e[0]+e[1]+e[2])/3;return e.map(v=>v-n);
}
// la frase del ayudante, una sola: por dónde flojean, si se nota, o qué idea les molesta
const TEC_ID={toque:'quiere la pelota. Apretarlos arriba les molesta',presion:'sale a presionar. El contragolpe les duele',cerrojo:'se mete atrás. Hay que tener paciencia y tocar',contra:'espera para salir de contra. Mejor no regalarse',directo:'juega directo, a la pelota larga',parejo:'juega parejo, sin nada raro'};
function pvConsejo(p){const z=p.zr=p.zr||pvZonaR(p),i=z.indexOf(Math.min(...z)),Q=nombre(p.r);return z[i]<=-1.8?`${Q} flojea ${TEC_SU[i+1]}`:`${Q} ${TEC_ID[p.re]||TEC_ID.parejo}`;}
// las formaciones: el que tiene más gente en el medio maneja el partido; si atacan casi tantos como defienden, hay goles
function pvForma(f,r){
  const[D,M,A]=FORMAS[f]||FORMAS['4-3-3'],[d,m,a]=FORMAS[r]||FORMAS['4-3-3'],k=Math.max(-2,Math.min(2,M-m));let x=.022*k,y=-.022*k;
  if(A>=d-1)x+=.06;else if(A===1&&d>=5)x-=.04;if(a>=D-1)y+=.06;else if(a===1&&D>=5)y-=.04;
  return[Math.exp(x),Math.exp(y)];
}
/* --- la charla del entretiempo --- */
const CHARLA={calma:['Calmarlos','Bajar un cambio y volver a lo nuestro'],apreta:['Apretarlos','Levantarles la voz, así no alcanza'],felicita:['Felicitarlos','Decirles que van por buen camino']};
function pvCharla(p,k){ // 1 cayó bien, 0 ni fu ni fa, -1 cayó mal
  const x=p.gm-p.gr,d=pvFuerza(p)-S.teams[p.r].lv+(S.config.localia&&!p.n?LOC_BASE*factorLocal(p.h)*(p.loc?1:-1):0),fav=d>5,men=d<-5,ro=p.vac.length>0;
  const r=k==='apreta'?(x<=-3?-1:x<0?1:x===0?(men?-1:1):x===1&&fav?0:-1):k==='felicita'?(x>=2?1:x===1?(fav?0:1):x===0?(men?1:fav?-1:0):x===-1&&men?0:-1):(ro||x<=-2||x===1||men&&x<1?1:0);
  const m=S.mc,ya=(m.chs||[]).slice(-2);m.chs=[...(m.chs||[]),k].slice(-3);p.ch={k,r,m:ya.length===2&&ya.every(q=>q===k)?1:0}; // siempre lo mismo, ya no lo escuchan
  pvDi(p,'tc',0,pvUno({calma:{1:['Los calmaste. Salen más ordenados'],0:['Te escucharon, pero no cambió mucho']},apreta:{1:['Les tocaste el orgullo. Salen con todo'],0:['Te miraron en silencio'],'-1':['Se la agarraron con vos. Salen nerviosos']},felicita:{1:['Salen agrandados, con confianza'],0:['Agradecieron y nada más'],'-1':['Se relajaron. No era momento']}}[k][r]));return p.ch;
}
const pvChEf=p=>{const c=p.ch;if(!c||!c.r)return[1,1];const q=c.m?.4:1;return c.r>0?[Math.exp(.075*q),Math.exp(-.065*q)]:[Math.exp(-.06),Math.exp(.06)];};
// cambiar la formación en el entretiempo: los que están en la cancha se acomodan en los lugares nuevos
function pvArma(p,f){
  if(!FORMAS[f]||f===p.fo)return;const L=p.on.filter(k=>k&&mcJ(k)),J=L.map(mcJ),C=mcSlots(f).map(s=>s[3]),fj=C.map(()=>null),ar=J.find(j=>jk(j)===p.on[0]);if(ar)fj[0]=ar;
  const E=puArma(J,C,(j,c)=>mcRinde(j,c),fj);p.on=E.map(j=>j?jk(j):null);p.fo=f;p.vac=p.on.map((k,i)=>k?-1:i).filter(i=>i>=0);pvR0(p);pvDi(p,'tc',0,`Pasamos a jugar ${f.replace(/-/g,'\u2011')}`);
}
function pvIdea(p,e){if(!IDEAS[e]||(p.es||S.mc.dt.es)===e)return;p.es=e;pvDi(p,'tc',0,`Ahora jugamos a otra cosa: ${IDEAS[e][0].toLowerCase()}`);}
// todo junto: por cuánto se multiplican los goles tuyos y los de ellos
function pvTecnico(p){const[a,b]=pvForma(p.fo,p.rf),[c,d]=pvChEf(p),l=p.la?Math.max(-6,Math.min(6,pvLado(p)[p.la-1])):0;return[a*c*Math.exp(.028*l),b*d];}

/* --- lo que se ve --- */
// el vestuario, pintado con los colores del club (el dibujo es del usuario: per/vestuario.webp y los trazos v*)
const FIG_VT=[[205,340,3],[425,350,0],[868,345,0],[1042,350,0],[1205,360,-3]]; // el medio de cada camiseta y cuánto se inclina
function figVest(tid){
  const T=S.teams[tid],[a,b]=colores(T),fr=FRANJAS.has(T.n),k='fv'+(++figN),A=figLum(a)<figLum(b),os=A?a:b,osc=figLum(os)<.12?'#2A2B2E':figLum(os)>.55?'#22345F':os,pl=(c,q)=>`<path d="${FIG_T[q]}" fill="${c}" fill-rule="evenodd"/>`;
  return`<svg class="esc-f" viewBox="0 0 1344 756" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><clipPath id="${k}"><path d="${FIG_T.vCam}" clip-rule="evenodd"/></clipPath></defs>${pl(a,'vCam')}${fr?`<g clip-path="url(#${k})" fill="${b}">${FIG_VT.map(([x,y,g])=>`<g transform="rotate(${g} ${x} ${y})">${[-4,-3,-2,-1,0,1,2,3,4].map(i=>`<rect x="${x+i*24-6}" y="${y-90}" width="12" height="210"/>`).join('')}</g>`).join('')}</g>`:''}${pl(fr&&figLum(b)>figLum(a)?a:b,'vSho')}${pl(a,'vMed')}${pl(osc,'vBuz')}${pl('#2B3140','vPan')}${figI('vestuario',1344,756)}</svg>`;
}
const pvY=y=>y-1.5,pvLugP=f=>mcSlots(f).map(([p,x,y])=>{const c=y!==50&&Math.abs(y-50)<14;return[c&&p!=='A'?x-5:x,50+(y-50)*(c?1.14:.92)];}),pvAyud=()=>dtSvg([0,1,2,4,5,6,7].filter(c=>c!==S.mc.dt.c%FIG_DT)[S.mc.club.length%6||1],'#3D62B5','#A7B2C8','51 34 168 168');
// la franja de la previa: una frase y, si querés, por dónde atacar
const vPvAyuda=p=>`<div class="pt-ay"><i>${pvAyud()}</i><p>${esc(pvConsejo(p))}</p><div role="group" aria-label="Por dónde atacar">${['Por izquierda','Por el medio','Por derecha'].map((n,i)=>`<button data-act="pvLa" data-v="${i+1}" aria-pressed="${p.la===i+1}">${n}</button>`).join('')}</div></div>`;
// el entretiempo
function vPvEnt(p,t){
  const c=p.ch,e=p.es||S.mc.dt.es,q=ui.pve,id=IDEAS[e]?e:mcEs(),ch='<svg class="fl" width="12" height="8" viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1l5 5.500L11 1z" fill="currentColor"/></svg>';
  const res=()=>({1:'Les llegó',0:'Ni fu ni fa','-1':'Les cayó mal'})[c.r]+(c.m&&c.r>0?', aunque ya te lo escucharon':'');
  const op=q==='es'?Object.keys(IDEAS).map(k=>[k,IDEAS[k][0],k===id]):q==='fo'?Object.keys(FORMAS).map(k=>[k,k,k===p.fo]):[];
  const der=q?`<section class="mc-p en-op"><h2>${q==='es'?'A qué jugamos':'Cómo nos paramos'}</h2><div>${op.map(([k,n,s])=>`<button class="en-b" data-act="pvEl" data-v="${k}" aria-pressed="${s}"><b>${n}</b></button>`).join('')}</div></section>`
   :`<section class="mc-p en-ch"><h2>La charla</h2><div>${Object.keys(CHARLA).map(k=>{const y=c&&c.k===k;return`<button class="en-b" data-act="pvCh" data-v="${k}" aria-pressed="${!!y}"${c&&!y?' disabled':''}><b>${CHARLA[k][0]}</b><small>${y?res():CHARLA[k][1]}</small></button>`;}).join('')}</div></section>`;
  return`<div class="ptd viv ent">${pvCab('pvInicio',pvTit(p),pvBt('pvFin','Ir al final','<path d="M5 6l7 6-7 6zM13 6l7 6-7 6z"/>'))}${pvMarca(p)}<div class="en-2"><div class="en-i"><div class="en-v">${figVest(t)}</div><section class="mc-p en-n"><h2>Los números</h2><div class="pt-n">${pvNum(p)}</div></section></div><div class="en-d">${der}<section class="mc-p en-sa"><h2>Cómo salimos</h2><div><button class="en-b" data-act="pvAb" data-v="es" aria-expanded="${q==='es'}"><b>${IDEAS[id][0]}</b>${ch}</button><button class="en-b" data-act="pvAb" data-v="fo" aria-expanded="${q==='fo'}"><b>${p.fo}</b>${ch}</button></div></section></div></div>
<footer class="pt-pie vivo"><button class="btn" data-act="pvCam"${p.cam?'':' disabled'}>${p.cam?`Cambios, ${p.cam===1?'queda 1':'quedan '+p.cam}`:'Sin cambios'}</button><button class="btn prim" data-act="pvPau">Segundo tiempo</button></footer></div>`;
}
