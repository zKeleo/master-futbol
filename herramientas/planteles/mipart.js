/* ---------- Mi club: el partido en vivo ----------
   Un solo motor para mirarlo o para saltearlo. S.mc.pv es el partido que se está jugando: se guarda, así que si se cierra el juego sigue donde
   estaba. Los goles esperados son los de siempre (mcIdea y mcAjustes) repartidos por minuto. El
   cansancio del partido se compara con el de los once que empezaron: si no tocás nada, da lo mismo que antes; si entra uno fresco, suma. */
const PV_MS=333,PV_CR={presion:'toque',toque:'cerrojo',cerrojo:'contra',contra:'presion'},PV_AC=[[.74,.77,.88],[1,1,1],[1.2,1.25,1.14]],PV_PO={toque:8,presion:4,contra:-7,directo:-4,cerrojo:-11,parejo:0};
// la fecha se juega por partes: primero la liga y después cada copa. se.cop son las copas de esta fecha que faltan
let PV_H=[],PV_U=null,PV_YA=false,tPv=null,PV_C=null,PV_CC=['',''],CU_HOY=null;
const fePen=()=>S.se.cop&&S.se.cop.length?S.se.cop:null,pvFe=()=>S.se.fecha+(fePen()?0:1),cuPend=(id,f)=>!!fePen()&&f===S.se.fecha&&S.se.cop.includes(id);
// las tarjetas cuentan por torneo: esta es la del próximo partido (o la del que se está jugando)
function pvComp(){if(PV_C)return PV_C;const k=[S.mc.club,S.year,S.se.fecha,(S.se.cop||[]).join()].join('|');if(PV_CC[0]!==k){const x=mcProx()[0];PV_CC=[k,x?x.c:''];}return PV_CC[1];}
function copasAparte(f){
  const se=S.se,H=Object.keys(se.copas).filter(id=>se.copas[id].fechas.includes(f)),L=Object.keys(se.ligas).filter(id=>se.ligas[id].rounds[f-1]&&se.ligas[id].rounds[f-1].length);if(!H.length)return[];pvLlaves(f);
  if(S.mc){const t=S.mc.club,mio=H.filter(id=>mcProx(f).some(x=>x.c===id&&x.f===f)),li=L.some(id=>se.ligas[id].rounds[f-1].some(m=>m[0]===t||m[1]===t));return li?mio:mio.slice(1);}
  if(!L.length)return[];return H.filter(id=>{const c=se.copas[id];return c.def.p===S.miPais||c.def.p==='INT'&&(c.teams||[]).some(t=>S.teams[t]&&S.teams[t].p===S.miPais);});
}
const fePaso=()=>{const L=fePen(),n=nomComp(L[0]);return L.length>1&&!S.mc?'Jugar las copas':`Jugar ${artCopa(n)} ${n}`;};
const mcSu=(k,c=pvComp())=>(S.mc.sus||{})[c+'~'+k]||0,mcSus=k=>mcSu(k)>0,mcAm=(k,c=pvComp())=>(S.mc.am||{})[c+'~'+k]||0,mcNo=k=>mcLes(k)||mcSus(k),pvA=()=>S&&S.mc&&S.mc.pv||null;
const pvCruce=(a,b)=>PV_CR[a]===b?1:PV_CR[b]===a?-1:0,pvUno=l=>l[Math.floor(Math.random()*l.length)];
const pvAp=k=>{const j=mcJ(k);return esc(j?apellidoJ(j[0],j[3]):k.split('|')[0]);};
// cómo juega el rival: sale del club, del año y de quién es mejor
function pvEstilo(t,dif){const L=dif>7?['cerrojo','contra','parejo','contra']:dif<-7?['toque','presion','presion','parejo']:['toque','presion','contra','directo','parejo','cerrojo'];return L[hash(t+'|e|'+S.year)%L.length];}
function pvRival(t,f){
  const[d,m]=FORMAS[f],q={P:1,D:d,M:m,A:10-d-m},P=plantel(t,S.se.year),J=S.jug&&S.jug[t]&&S.jug[t].length>10?S.jug[t]:null,lv=S.teams[t].lv,on=[],b=[];
  if(!J){let n=0;for(const p of['P','D','M','A'])for(let i=0;i<q[p];i++){const x=p==='P'?null:P[P.length-1-(n%P.length)];on.push({j:[x?x.n:'Arquero',on.length+1,p,S.teams[t].p,0,Math.round(lv)],x:x?P.indexOf(x):-1,w:x?x.w:0});if(x)n++;}return{on,b};}
  for(const p of['P','D','M','A'])J.map((j,i)=>[j,i]).filter(([j])=>j[2]===p).sort((a,b)=>b[0][5]-a[0][5]).slice(0,q[p]+2).forEach(([j,i],k)=>{const x=P.findIndex(r=>r.j===i),o={j:j.slice(0,6),x,w:x<0?0:P[x].w};(k<q[p]?on:b).push(o);});
  return{on,b};
}
function pvNuevo(cid,h,a,n){
  const m=S.mc;if(m.on.some(k=>k&&mcNo(k)))mcMejores(true);const loc=m.club===h,r=loc?a:h,rf=Object.keys(FORMAS)[hash(r+'|f')%5];
  const p={c:cid,h,a,n:n?1:0,loc,r,f:S.se.fecha,st:'pre',min:0,gm:0,gr:0,act:0,cam:5,fo:m.f,on:m.on.slice(),ini:m.on.filter(Boolean),en:{},sa:{},km:{},pi:{},r0:[],vac:[],am:{},ro:[],les:[],as:{},re:pvEstilo(r,mcFuerza()-S.teams[r].lv),rf,ri:pvRival(r,rf),ra:{},rr:0,ev:[],go:[],ti:[0,0],ar:[0,0],po:0,x:50,y:50};
  for(const k of p.ini)pvEntra(p,k,0);pvR0(p);return p;
}
function pvEntra(p,k,min){const j=mcJ(k);p.en[k]=min;p.km[k]=0;p.pi[k]=!j?1:(10+mcPiernas()+mcPiernasT()+Math.max(0,edadJ(j)-31)*.5)/12*(1+Math.max(0,75-mcEn(k))/60);}
function pvR0(p){const sl=mcSlots(p.fo);p.r0=p.on.map((k,i)=>{const j=k&&mcJ(k);return j?mcRinde(j,sl[i][0]):null;});}
const pvDes=x=>7*Math.pow(Math.max(0,x)/90,1.2),pvPiernas=(p,k)=>Math.max(6,Math.round(mcEn(k)-34*p.km[k]/90));
function pvFuerza(p){
  const lv=S.teams[S.mc.club].lv;let s=0,n=0;p.on.forEach((k,i)=>{if(p.vac.includes(i))return;n++;s+=p.r0[i]==null?lv-18:p.r0[i]-pvDes(p.km[k])-(p.les.includes(k)?12:0);});
  let q=0;for(const k of p.ini)q+=pvDes(p.pi[k]*pvTk(p));return s/Math.max(1,n)+Math.max(-1,(mcQuimica()-6)*.35)+q/11;
}
// goles esperados en los 90 si todo siguiera como está ahora: [míos, del rival]
function pvTasas(p){
  const D=S.mc.dt,es=D.es,T=mcTac(),x=p.gm-p.gr,pl=p.min>75?x>0?T.pg:x<0?T.pp:'':'';if(pl)D.es=pl;
  const k=K[S.config.sorpresas]||2,adv=S.config.localia&&!p.n?LOC_BASE*factorLocal(p.h):0,dif=pvFuerza(p)-S.teams[p.r].lv,e=mcEs(),d=(dif+(p.loc?adv:-adv))/100*(e==='directo'?.82:1),[f,c]=mcIdea(dif),[f2,c2]=mcAjustes(dif),z=.05*pvCruce(e,p.re),A=PV_AC[p.act+1];
  D.es=es;const no=p.vac.length,ot=p.rr;
  return[1.25*Math.exp(k*d)*f*f2*(1+z)*A[0]*Math.pow(.7,no)*Math.pow(1.3,ot),1.25*Math.exp(-k*d)*c*c2*(1-z)*A[1]*Math.pow(1.3,no)*Math.pow(.7,ot),dif,e];
}
function pvW(k,i){const j=mcJ(k);if(!j)return 0;const B={P:0,D:1.1,M:3.6,A:10}[j[2]],gol=j[7]>30?Math.min(1.7,.65+1.4*j[8]/j[7]*(j[2]==='A'?1.6:j[2]==='M'?4:12)):1;return+(B*Math.pow(1.09,j[5]-S.teams[S.mc.club].lv)*gol*mcPeso(k,i)).toFixed(3);}
function pvSorteo(L){let t=0;for(const x of L)t+=x[1];if(!t)return L.length?L[Math.floor(Math.random()*L.length)][0]:null;t*=Math.random();for(const x of L)if((t-=x[1])<=0)return x[0];return L[L.length-1][0];}
// el minuto con lo agregado: 45.02 es 45+2. p.xt son los minutos agregados que van y p.tk todos los jugados
const pvM=p=>+(p.min+(p.xt||0)/100).toFixed(2),pvTk=p=>p.tk==null?p.min:p.tk,mTx=m=>Number.isInteger(m)?m+"'":Math.floor(m)+'+'+Math.round(m%1*100)+"'";
const pvDi=(p,t,l,h)=>p.ev.push([pvM(p),t,l,h]);
// cuánto agrega el juez: goles, cambios, tarjetas y lesiones de ese tiempo, y algo de lo que se perdió
function pvAgrega(p,seg){const P={gol:.5,am:.2,ro:.8,le:1,ca:.4};let t=seg?2.2:.8;for(const e of p.ev)if(seg?e[0]>=46:e[0]<=45)t+=P[e[1]]||0;return Math.max(seg?3:1,Math.min(seg?9:5,Math.round(t+Math.random()*1.2)));}
const PV_T={
  gol:['¡Gol de X! La puso Z','¡Gol de X! Definió cruzado','¡Gol de X, de cabeza!','¡Gol de X desde afuera del área!','¡Gol de X! Aprovechó el rebote'],golr:['Gol de X para Q','X no perdona. Gol de Q','Gol de Q: X, solo en el área'],
  at:['Tapadón de K a X','Remate de X, la agarra K','K le saca el gol a X','K la manda al córner'],atr:['Gran atajada de K','K se la saca a X','K responde bien ante X','Mano a mano: K le gana a X'],
  fu:['X la tira por arriba','X prueba de lejos y se va ancha','Cabezazo de X, apenas afuera','X define apurado y la pierde'],fur:['X la tira afuera','Se salvaron: X la tiró por arriba','X remata desviado','Cabezazo de X, cerca del palo']};
// un minuto de partido. solo: sin nadie mirando, el ayudante cambia al lesionado
function pvMin(p,solo){
  const m=S.mc,sl=mcSlots(p.fo),T=mcTac(),[g,c,dif,e]=pvTasas(p),ex=p.ag>0;if(p.tk==null){p.tk=p.min;if(p.min>45)p.seg=1;}p.tk++;if(ex)p.xt=(p.xt||0)+1;else p.min++;const q=ex?0:p.min,w=(.82+.36*p.min/91)/90*.91,az=Math.random,Q=esc(nombre(p.r));let r='';
  if(q===1){const z=pvCruce(e,p.re),n=IDEAS[p.re][0].toLowerCase();pvDi(p,'pi',0,p.re==='parejo'?`Arrancó. ${Q} juega parejo, sin sorpresas`:`Arrancó. ${Q} sale con ${n}${z>0?'. A lo de ustedes le viene bien':z<0?'. Es lo que más les cuesta':''}`);}
  for(const k of p.on)if(k)p.km[k]+=p.pi[k]*PV_AC[p.act+1][2];
  p.po+=Math.max(24,Math.min(76,50+(PV_PO[e]-PV_PO[p.re])*.8+dif*.5+[-5,0,3][p.act+1]-6*p.vac.length+6*p.rr+(az()-.5)*24));
  p.x=Math.max(14,Math.min(86,p.x+(az()-.5)*44+(50-p.x)*.2));p.y=Math.max(16,Math.min(84,50+(az()-.5)*68));
  const mios=(f)=>pvSorteo(p.on.map((k,i)=>[[k,i],k?f(k,i):0]).filter(x=>x[0][0]&&x[1]>0)),arq=p.on[0],suyo=f=>pvSorteo(p.ri.on.map(o=>[o,f(o)]).filter(x=>x[1]>0)),ap=o=>esc(apellidoJ(o.j[0],o.j[3])),tx=(k,x,K1,Z)=>pvUno(PV_T[k]).replace('X',`<b>${x}</b>`).replace('Q',Q).replace('K',K1||'el arquero').replace('Z',Z||'');
  // vos
  const kr=p.ri.on.find(o=>o.j[2]==='P');
  if(az()<g*w&&p.gm<9){const x=mios(pvW)||[p.on.find(Boolean),p.on.findIndex(Boolean)],z=az()<.75?mios((k,i)=>k===x[0]||sl[i][0]==='P'?0:{D:1,M:3,A:2.2}[sl[i][0]]):null;p.gm++;p.ti[0]++;p.ar[0]++;p.go.push([0,x[0],x[1],pvM(p)]);p.x=90;p.y=50;if(z)p.as[z[0]]=(p.as[z[0]]||0)+1;
    pvDi(p,'gol',0,z&&az()<.6?PV_T.gol[0].replace('X',`<b>${pvAp(x[0])}</b>`).replace('Z',pvAp(z[0])):pvUno(PV_T.gol.slice(1)).replace('X',`<b>${pvAp(x[0])}</b>`));r='gol';}
  else if(az()<(1.2+1.6*g)/90){const x=mios(pvW);p.ti[0]++;p.ar[0]++;if(x&&az()<.9){pvDi(p,'at',0,tx('at',pvAp(x[0]),kr?ap(kr):''));p.x=86;}}
  else if(az()<(3+2.2*g)/90){const x=mios(pvW);p.ti[0]++;if(x&&az()<.5){pvDi(p,'ti',0,tx('fu',pvAp(x[0])));p.x=84;}}
  // ellos
  if(az()<c*w&&p.gr<9){let x=suyo(o=>o.w);const P=plantel(p.r,S.se.year);if(!x)x={x:0,j:[P[0].n,0,'A',S.teams[p.r].p]};p.gr++;p.ti[1]++;p.ar[1]++;p.go.push([1,Math.max(0,x.x),0,pvM(p)]);p.x=10;p.y=50;pvDi(p,'gol',1,tx('golr',ap(x)));r='golr';}
  else if(az()<(1.2+1.6*c)/90){const x=suyo(o=>o.w);p.ti[1]++;p.ar[1]++;if(x&&az()<.9){p.at=(p.at||0)+1;pvDi(p,'at',1,tx('atr',ap(x),arq?pvAp(arq):''));p.x=14;}}
  else if(az()<(3+2.2*c)/90){const x=suyo(o=>o.w);p.ti[1]++;if(x&&az()<.5){pvDi(p,'ti',1,tx('fur',ap(x)));p.x=16;}}
  // tarjetas
  const cu=(.5+p.min/90)/90*.93,pt={P:.15,D:1.2,M:1.2,A:.7};
  if(az()<[1.8,2.2,2.7][T.int]*cu){const x=mios((k,i)=>pt[sl[i][0]]*(p.am[k]?.22:1));if(x){const k=x[0];if(p.am[k]){pvRoja(p,k,x[1],1);r='roja';}else{p.am[k]=p.min;pvDi(p,'am',0,`Amarilla para <b>${pvAp(k)}</b>`);}}}
  else if(az()<.06/90){const x=mios((k,i)=>sl[i][0]==='P'?0:pt[sl[i][0]]);if(x){pvRoja(p,x[0],x[1],0);r='roja';}}
  if(az()<2.2*cu){const o=suyo(o=>pt[o.j[2]]*(p.ra[o.j[0]]?.22:1));if(o){if(p.ra[o.j[0]]){p.rr++;p.ri.on.splice(p.ri.on.indexOf(o),1);pvDi(p,'ro',1,`Segunda amarilla y roja para <b>${ap(o)}</b>. ${Q} queda con ${11-p.rr}`);}else{p.ra[o.j[0]]=p.min;pvDi(p,'am',1,`Amarilla para ${ap(o)}`);}}}
  else if(az()<.06/90){const o=suyo(o=>o.j[2]==='P'?0:pt[o.j[2]]);if(o){p.rr++;p.ri.on.splice(p.ri.on.indexOf(o),1);pvDi(p,'ro',1,`Roja para <b>${ap(o)}</b>. ${Q} queda con ${11-p.rr}`);}}
  // lesiones
  p.on.forEach((k,i)=>{if(!k||p.les.includes(k)||az()>=.011/90*ecMedico()*(mcEn(k)<60?2:1))return;p.les.push(k);pvDi(p,'le',0,`Se lesionó <b>${pvAp(k)}</b>`);if(solo){const b=pvBanco(p,sl[i][0])[0];if(b&&p.cam)pvCambia(p,i,jk(b));}else r='les';});
  if(solo&&!p.mj&&!ex&&(q===62||q===71||q===79)&&p.cam>2)canAyuda(p);
  // los cambios de ellos
  if(q>54&&q<84&&p.ri.b.length&&(p.rc||0)<4&&az()<.13){const n=p.ri.b.splice(Math.floor(az()*p.ri.b.length),1)[0],i=p.ri.on.findIndex(o=>o.j[2]===n.j[2]&&o.j[2]!=='P');if(i>=0){pvDi(p,'ca',1,`En ${Q} entra ${ap(n)} por ${ap(p.ri.on[i])}`);p.ri.on[i]=n;p.rc=(p.rc||0)+1;}}
  if(q===45||q===90){p.ag=pvAgrega(p,q===90);pvDi(p,'re',0,`Se ${p.ag===1?'agrega 1 minuto':`agregan ${p.ag} minutos`}`);if(!r)r='agr';}
  else if(ex&&p.xt>=p.ag){p.ag=0;if(p.min===45){pvDi(p,'pi',0,'Terminó el primer tiempo');p.xt=0;p.seg=1;if(!r||r==='at')r='ent';else p.ent2=1;}else{p.st='fin';pvNotas(p);}}
  return r;
}
function pvRoja(p,k,i,dos){p.ro.push([k,dos]);p.vac.push(i);p.on[i]=null;p.sa[k]=p.min;p.r0[i]=null;pvDi(p,'ro',0,`${dos?'Segunda amarilla y roja':'Roja directa'} para <b>${pvAp(k)}</b>. Quedan ${11-p.vac.length}`);}
const pvBanco=(p,pu)=>mcL().filter(j=>p.en[jk(j)]==null&&!mcNo(jk(j))).sort((a,b)=>mcRinde(b,pu||b[2])-mcRinde(a,pu||a[2]));
function pvCambia(p,i,k){const s=p.on[i];p.sa[s]=p.min;p.on[i]=k;pvEntra(p,k,p.min);p.cam--;pvR0(p);pvDi(p,'ca',0,`Entra <b>${pvAp(k)}</b> por ${pvAp(s)}`);}
function pvMueve(p,i,j){[p.on[i],p.on[j]]=[p.on[j],p.on[i]];p.vac=p.vac.map(v=>v===i?j:v===j?i:v);pvR0(p);}
const pvJugo=(p,k)=>Math.max(0,(p.sa[k]==null?p.min:p.sa[k])-p.en[k]);
function pvNotas(p){
  p.no={};const G={},sl=mcSlots(p.fo),d=p.gm-p.gr;for(const g of p.go)if(!g[0])G[g[1]]=(G[g[1]]||0)+1;p.gx=G;
  for(const k in p.en){const j=mcJ(k),mi=pvJugo(p,k);if(!j||mi<1&&!G[k])continue;const at=j[2]==='P'||j[2]==='D';
    p.no[k]=+Math.max(2.5,Math.min(10,6+gauss()*.45*Math.min(1,mi/60+.3)+(G[k]||0)*1.15+(p.as[k]||0)*.55+(j[2]==='P'?(p.at||0)*.22:0)+(at?(p.gr?-.22*Math.max(0,p.gr-1):mi>60?.5:.1):0)+Math.sign(d)*.35+(j[5]-S.teams[p.r].lv)*.02-(p.am[k]?.3:0)-(p.ro.some(r=>r[0]===k)?1.9:0))).toFixed(1);}
}
/* --- el titular que vuelve: solo si nadie tocó ese lugar mientras faltaba --- */
function mcFalta(i,k,s){const m=S.mc,F=m.fal=(m.fal||[]).filter(x=>x[3]===m.f),x=F.find(x=>x[0]===i&&x[2]===k);if(x)x[2]=s;else F.push([i,k,s,m.f]);}
function mcVuelven(){const m=S.mc;m.fal=(m.fal||[]).filter(([i,k,s,f])=>{if(f!==m.f||m.on[i]!==s||!mcJ(k)||m.on.includes(k))return false;if(mcNo(k)||mcEn(k)<70)return true;m.on[i]=k;m.nov.push({k:'vuelve',j:k,s});return false;});}
/* --- meterlo en la temporada --- */
function mcJugar(h,a,d,k,neutral){ // lo pide la fecha: si se jugó en vivo, vale ese; si no, se juega acá
  let p=PV_H.find(p=>p.h===h&&p.a===a&&!p.us);if(!p){p=pvNuevo('',h,a,neutral);while(p.st!=='fin')pvMin(p,true);}
  p.us=1;PV_U=p;return p.loc?[p.gm,p.gr]:[p.gr,p.gm];
}
function mcPartido(cid,h,a,gh,ga){
  const m=S.mc;if(m.club!==h&&m.club!==a)return;let p=PV_U;PV_U=null;if(!p||p.h!==h||p.a!==a){p=pvNuevo(cid,h,a);p.min=90;p.st='fin';}
  const slot={},quien=[],fila=(k,i)=>{const j=mcJ(k);let x=m.pg.findIndex(q=>q[2]===k&&q[4]===i);if(x<0&&j)x=m.pg.push([j[0],apellidoJ(j[0],j[3]),k,pvW(k,i),i])-1;return x;};
  p.on.forEach((k,i)=>{if(k)slot[k]=i;});for(const g of p.go)if(!g[0]&&slot[g[1]]==null)slot[g[1]]=g[2];
  m.sus=m.sus||{};m.am=m.am||{};const cc=cid+'~';for(const k in m.sus)if((k.startsWith(cc)||!k.includes('~'))&&--m.sus[k]<1)delete m.sus[k];p.fa=[];
  for(const k in p.en){const j=mcJ(k),mi=pvJugo(p,k);if(!j||mi<1&&!p.go.some(g=>g[1]===k))continue;const i=slot[k]==null?p.ini.includes(k)?Math.max(0,m.on.indexOf(k)):0:slot[k];quien.push(fila(k,i));
    canJugo(j,mi,p.no&&p.no[k]);m.pj[k]=(m.pj[k]||0)+1;m.en[k]=Math.max(20,Math.round(mcEn(k)-(10+mcPiernas()+mcPiernasT()+Math.random()*4+Math.max(0,edadJ(j)-31)*.5)*Math.max(.15,mi/90)));
    if(p.les.includes(k)){const d=1+Math.floor(Math.pow(Math.random(),2)*9*ecMedico());m.les[k]=S.se.fecha+d;m.nov.unshift({k:'les',j:k,d});}
    const ro=p.ro.find(r=>r[0]===k);if(ro){m.sus[cc+k]=!ro[1]&&Math.random()<.3?2:1;p.fa.push([k,m.sus[cc+k],'roja']);}
    else if(p.am[k]&&(m.am[cc+k]=(m.am[cc+k]||0)+1)>=5){m.am[cc+k]=0;m.sus[cc+k]=1;p.fa.push([k,1,'cinco amarillas']);}}
  const q=mcClave(cid,h,a,gh,ga);m.al[q]=m.al[q]||quien;
  if(p.go.length){m.gl=m.gl||{};const o=l=>p.go.filter(g=>g[0]===l).map(g=>[l?g[1]:fila(g[1],g[2]),g[3]]).filter(g=>g[0]>=0);(m.gl[q]=m.gl[q]||[]).push([h,o(0),o(1),S.se.fecha]);}
  const d=m.club===h?gh-ga:ga-gh;m.bal[0]++;m.bal[d>0?1:d?3:2]++;
  m.conf=Math.max(0,Math.min(100,m.conf+(d>0?2.2:d?-2.4:-.2)*(clasicoNombre(h,a)?1.8:1)));
  ecPartido(cid,h,a,d);
}
// los goles de un partido tuyo, con su autor y su minuto. En las llaves la ida y la vuelta pueden terminar igual: se distinguen por la fecha o por quién fue local
function pvGoles(cid,cl,a,b,ga,gb,fe){
  const L=S.mc.gl&&S.mc.gl[mcClave(cid,a,b,ga,gb)];if(!L)return null;const de=t=>L.filter(x=>x[0]===t),x=L.length<2?L[0]:fe&&L.find(x=>x[3]===fe)||(cl[0]==='k'?((/\.0$/.test(cl)?de(b):[]).pop()||de(a).pop()||L[0]):de(a)[0]||L[0]),n=plantel(S.mc.club===a?b:a,S.se.year).length;
  if(x[2].some(g=>g[0]>=n)||x[1].length!==(mcMio(a)?ga:gb)||x[2].length!==(mcMio(a)?gb:ga))return null;const c=l=>l.map(g=>g.slice());return mcMio(a)?[c(x[1]),c(x[2])]:[c(x[2]),c(x[1])];
}
// las llaves de la próxima fecha se sortean antes, para saber contra quién te toca
function pvLlaves(f=S.se.fecha+1){
  const se=S.se;if(se.fin)return;
  for(const id in se.copas){const c=se.copas[id],i=c.fechas.indexOf(f);if(i<0)continue;if(!c.teams&&f>se.L)prepararCopa(c,clasificados(c.def,'actual'));if(!c.teams||c.n<2||c.L)continue;const s=c.plan.slots[i];if(s&&s.k!=='g'&&!c.ko[s.r])c.ko[s.r]=armarRonda(c,s.r);}
  PV_CC=['',''];
}
// como si ya estuviera en la fecha y el torneo del partido
function pvCon(fn){const c=PV_C,d=fePen()?0:1;S.se.fecha+=d;PV_C=S.mc.pv?S.mc.pv.c:c;try{return fn();}finally{S.se.fecha-=d;PV_C=c;}}
function pvHoy(){ // tu partido de ahora: el de la liga o, si ya pasó, el de la copa
  const m=S.mc,se=S.se,t=m.club;if(se.fin)return null;const f=pvFe(),x=mcProx()[0];if(!x||x.f!==f)return null;
  const c=se.copas[x.c],s=c&&!c.L?c.plan.slots[c.fechas.indexOf(f)]:null,h=x.loc?t:x.r,a=x.loc?x.r:t,ko=s&&s.k!=='g',l=ko&&c.ko[s.r]&&c.ko[s.r].ties.find(k=>k.a===t&&k.b===x.r||k.b===t&&k.a===x.r);
  return{c:x.c,h,a,n:x.n||!!(ko&&s.r===c.plan.R-1&&s.legs===1&&c.def.finalUnica),ida:l&&s.legs===2&&s.leg===1&&l.legs[0]?(l.a===t?l.legs[0]:[l.legs[0][1],l.legs[0][0]]):null};
}
function pvAbrir(){
  const m=S.mc;if(S.se.fin)return false;delete m.pvH;if(!fePen())pvLlaves();const x=pvHoy();if(!x)return false;const co=!!fePen()+x.c,P=TI_P;
  if(!(P&&P.re&&P.f===pvFe()&&P.y===S.year&&P.co===co)){tiAntes();TI_R=null;if(TI_P)TI_P.co=co;}
  m.pv={c:x.c};try{pvCon(mcAntes);m.pv=pvCon(()=>pvNuevo(x.c,x.h,x.a,x.n));}catch(e){delete m.pv;throw e;}if(x.ida)m.pv.ida=x.ida;ui.pvf=null;ui.pvc=null;ui.tab='mcSem';return true;
}
function pvSolo(p){pvCon(()=>{while(p.st!=='fin')pvMin(p,true);});}
// terminó: se juega el resto de esa parte de la fecha
function pvCierra(){
  const m=S.mc,p=m.pv;delete m.pv;ui.pvc=null;clearTimeout(tPv);PV_H=[p];PV_YA=true;if(TI_P)TI_R={m:TI_P.m,re:!!TI_P.re,i:{}};ui.etapa={};ui.rCopa=null;
  try{jugarFecha(true);}finally{PV_YA=false;PV_H=[];}tiDespues();if(TI_P)TI_P.re=false;guardar();return p;
}
function pvSigue(){ // de la pantalla del final a los otros resultados
  ui.pvf=null;despuesDeJugar();if(!ui.rev)return;const l=S.mc&&mcLiga(),L=l&&S.se.ligas[l.id],r=L&&L.rounds[S.se.fecha-1],i=r?r.findIndex(x=>mcMio(x[0])||mcMio(x[1])):-1;
  if(i>=0){r.unshift(r.splice(i,1)[0]);ui.rev.shown[l.id]=1;} // el tuyo ya lo viste: queda primero y a la vista
}
/* --- el reloj --- */
function pvTic(ms=0){
  clearTimeout(tPv);const p=pvA(),va=!!p&&p.st==='viv'&&!p.pa&&!ui.pvc&&!!$('.ptd.viv');sonFondo();if(!va)return;
  tPv=setTimeout(()=>{const p=pvA();if(!p||p.st!=='viv'||p.pa||ui.pvc||!$('.ptd.viv'))return;const n=p.ev.length,g0=p.gm,g1=p.gr;let r=pvCon(()=>pvMin(p));
    // si en el minuto del gol pasó otra cosa (una roja, una lesión), primero el festejo entero y después lo otro
    const gl=p.gm>g0?'gol':p.gr>g1?'golr':'',de=gl==='gol'?2800:gl?2000:r==='agr'?700:0;if(gl)sonPasa(gl==='gol'?'gol':'contra');else sonMinuto(p,n);
    if(gl&&(r==='les'||r==='roja')&&p.st!=='fin'&&!p.ent2){guardar();pvPinta(p,n,gl);const q=r;tPv=setTimeout(()=>{if(pvA()!==p||!$('.ptd.viv'))return;if(q==='les'&&p.cam&&p.on.some(k=>p.les.includes(k))){pvBorra(p,1);guardar();}render();},de);return;}
    if(gl)r=gl;
    if(p.st==='fin'){const fin=()=>{ui.pvf=pvCierra();sonFinal();render();};if(de){pvPinta(p,n,r);tPv=setTimeout(fin,de);}else fin();return;}
    if(r==='ent'||p.ent2){const pausa=()=>{p.ent2=0;p.pa=1;p.ent=1;son('pito2');guardar();render();};if(de){pvPinta(p,n,r);tPv=setTimeout(pausa,de);}else pausa();return;}
    if(r==='les'&&p.cam&&p.on.some(k=>p.les.includes(k))){pvBorra(p,1);guardar();render();return;}
    if(r&&r!=='agr')guardar();if(r==='roja'||r==='les'){render();return;}
    pvPinta(p,n,r);pvTic(de);},PV_MS+ms);
}
/* --- los sonidos: grabaciones reales y libres (arma_sonidos.py). Se apagan todos juntos en Configuración --- */
const SON={},SON_B={},SON_V={gol:1,contra:.75,uh:.62,pito:.3,pito2:.3,pito3:.32,tribuna:.34,campeon:.8,patea:.85,toca:.5,abre:.55,vuelve:.52,dale:.42};let sonC=null,sonF=null;
// algunos salen del mismo archivo, más grave o más bajo
const SON_HAY=['gol','contra','uh','pito','pito2','pito3','tribuna','campeon','patea','toca','abre'],SON_DE={vuelve:['abre',.77],dale:['patea',1.06]};
const SON_VUELTA=31.1; // lo que dura una vuelta exacta de la tribuna; sobra medio segundo de cada lado para que no se note la unión
function sonCtx(){if(AJ.mudo)return null;try{if(!sonC){const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;sonC=new C();}if(sonC.state!=='running')sonC.resume();}catch(e){return null;}return sonC;}
const sonBaja=n=>SON_B[n]=SON_B[n]||fetch('sonidos/'+n+'.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer();}).catch(e=>{delete SON_B[n];throw e;});
function sonTrae(n){return SON[n]=SON[n]||sonBaja(n).then(b=>new Promise((ok,no)=>sonC.decodeAudioData(b.slice(0),ok,no))).catch(()=>{delete SON[n];return null;});}
// el iPhone corta el sonido cuando salís del juego o bloqueás: con el toque siguiente se despierta, y si quedó trabado se hace de nuevo
let sonM=0;
addEventListener('pointerup',()=>{if(AJ.mudo||sonC&&sonC.state==='running'){sonM=0;return;}if(sonC&&sonM++){const v=sonC;sonC=null;sonM=0;try{v.close();}catch(e){}}if(sonCtx())for(const n of['abre','patea'])sonTrae(n);},true);
document.addEventListener('visibilitychange',()=>{if(!sonC)return;try{if(document.hidden)sonC.suspend();else{sonM=0;if(!AJ.mudo)sonC.resume();}}catch(e){}});
function son(n,o={}){
  const[f,vel]=SON_DE[n]||[n,1],c0=n&&SON_HAY.includes(f)&&sonCtx();if(!c0)return;const lis=c0.state==='running'?0:Promise.race([c0.resume(),new Promise(ok=>setTimeout(ok,400))]).catch(()=>{});
  Promise.all([sonTrae(f),lis]).then(([b])=>{const c=sonC;if(!c||!b||AJ.mudo)return;const s=c.createBufferSource(),g=c.createGain();s.buffer=b;s.playbackRate.value=vel*(o.vel||1);g.gain.value=(SON_V[n]||.5)*(o.v||1);s.connect(g).connect(c.destination);s.start();});
}
/* la tribuna de fondo: fuerte mientras se juega, bajita antes, en las pausas y al final. Sube y baja con lo que pasa */
const sonNivel=()=>{const V=pvA()||ui.pvf?$('.ptd'):null;return!V?0:V.closest('.jg')||$('.jg')?1.25:V.matches('.viv')&&!(pvA()||{}).pa?1:.42;};
// lleva la tribuna a donde va. Mientras alguien grita un gol queda callada (cal: hasta cuándo, x: cuánto se oye)
function sonVa(t=.35){const g=sonF.g.gain,h=sonC.currentTime,v=g.value,n=sonF.n*SON_V.tribuna;g.cancelScheduledValues(h);g.setValueAtTime(v,h);if(h<(sonF.cal||0)){g.setTargetAtTime(sonF.x*SON_V.tribuna,h,.07);g.setTargetAtTime(n,sonF.cal,.8);}else g.setTargetAtTime(n,h,t);}
function sonFondo(){
  const v=AJ.mudo?0:sonNivel();if(sonF&&sonF.c!==sonC)sonF=null;
  if(!v){if(sonF){const f=sonF;sonF=null;if(f.s)try{f.g.gain.cancelScheduledValues(sonC.currentTime);f.g.gain.setTargetAtTime(0,sonC.currentTime,.18);f.s.stop(sonC.currentTime+1);}catch(e){}}return;}
  if(!sonF){const c=sonCtx();if(!c)return;const f=sonF={c,n:v};for(const n of SON_HAY)sonTrae(n);
    sonTrae('tribuna').then(b=>{if(!b||sonF!==f||sonC!==c)return;const s=f.s=c.createBufferSource(),g=f.g=c.createGain();s.buffer=b;s.loop=true;s.loopStart=.5;s.loopEnd=.5+SON_VUELTA;g.gain.value=0;s.connect(g).connect(c.destination);s.start(0,.5+Math.random()*SON_VUELTA);sonVa(.5);});return;}
  if(sonF.n!==v){sonF.n=v;if(sonF.g)sonVa();}
}
const sonHay=()=>sonF&&sonF.g&&sonF.c===sonC;
function sonOla(x,seg){if(!sonHay()||sonC.currentTime<(sonF.cal||0))return;const g=sonF.g.gain,h=sonC.currentTime,v=g.value;g.cancelScheduledValues(h);g.setValueAtTime(v,h);g.setTargetAtTime(sonF.n*x*SON_V.tribuna,h,.12);g.setTargetAtTime(sonF.n*SON_V.tribuna,h+seg,.9);}
function sonCalla(seg,x=0){if(!sonHay())return;sonF.cal=sonC.currentTime+seg;sonF.x=x;sonVa();}
/* el que grita es el estadio: tu gol se grita si jugás en tu cancha, y el de ellos si jugás en la suya; si no, la tribuna se queda muda.
   En cancha neutral hay gente de los dos. Con el "uh" pasa lo mismo */
let sonU=-1e5; // el "uh" no se repite enseguida: si hubo uno hace poco, solo sube la tribuna
function sonPasa(q,o={}){const p=pvA()||ui.pvf,mia=!p||!!p.n||p.loc,suya=!!p&&(!!p.n||!p.loc);
  if(q==='gol'){if(mia){son('gol');sonCalla(2.7);}else sonCalla(3.2,.1);}else if(q==='contra'){if(suya){son('contra');sonCalla(3.4);}else sonCalla(3.2,.1);}
  else if(q==='uh'){if(!(o.riv?suya:mia))return;if(!o.ya&&performance.now()-sonU<8000){sonOla(1.35,1.2);return;}sonU=performance.now();son('uh',{vel:.95+Math.random()*.1});sonOla(1.3,1.6);}
  else if(q==='falta')son('pito');else son(q);}
// lo que salió en el relato de este minuto, si no fue gol
function sonMinuto(p,n){const l=p.ev.slice(n).map(e=>e[1]+(e[2]?1:0));if(l.some(x=>/^ro/.test(x)))sonPasa('falta');else for(const k of[0,1])if(l.some(x=>x==='at'+k||x==='ti'+k))sonPasa('uh',{riv:k});}
function sonFinal(){const p=ui.pvf;son('pito3');if(p&&p.c&&/^¡Campeones/.test(pvCopa(p)))setTimeout(()=>{son('campeon');sonCalla(10);},1500);}
// el festejo del título, una vez por temporada: el tuyo, o el del campeón que mirás en el Simulador
let sonFes='';
function sonTitulo(){
  let k='';const t=$('.mj-te .mj-ty p:not(.no)'),h=S.hist[S.hist.length-1];if(t&&/^Campeón/.test(t.textContent))k='m'+S.year;else if($('.cierre .heroe')&&h&&(!S.mc||mcMio($('.heroe-nom').dataset.id)))k='s'+h.year;
  if(!k||(k=(S.gid||'')+k)===sonFes)return;sonFes=k;if(sonC&&sonC.state==='running')son('campeon');
}
/* los botones: suenan los que abren otra pantalla, los que vuelven y los que ponen algo en marcha. Elegir, sumar o restar no suena */
const SB_DALE=/^(jugar|varias|hastaFin|mcFirma|mjFirma|mcFundar|crEmpezar|crListo|fuListo|elegirPais|nueva|libroFin|rtYa|rtSigue|mjSigue|mcSigue|mjCura|tiSi|tiEdOk|mrcMandar|mrcPagar|seguir|paAbrir)$/,
  SB_VUELVE=/^(cerrar|[a-z]+Volver|[a-z]+Atras|[a-z]+Cerrar|[a-z]+Sale|[a-z]+Salir|pvDes|pvNo|tiNo|pvInicio|bvCancelar)$/,
  SB_ABRE=/^(tab|partidas|paNueva|nmModo|bvModo|bvElegir|cfAbre|cfCred|cfPacks|pfAbre|pfEdit|rtLista|rtVer|rtElegir|rtOtro|equipo|jugador|liga|copa|irLiga|irCopa|edLiga|edCopa|nuevaLiga|nuevaCopa|crAbrir|emAbrir|emModelo|crModelos|alPlantel|libro|otros|datos|cierreLiga|palComp|histLiga|ptAbrir|pvCam|pvEq|pvSeg|sigRes|tiAbrir|tiVer|tiEdAbre|tiPlan|mjVer|mjTemp|mjOtra|mjHasta|mjSeg\d|mjLes|mcVerClubes|mcAClub|mcOtra|mcCambiar|mrcVer|mrcOtra|mrcVender|mrcResp|mrcVt|mrcPaso|fuPaso|crearEq|cambiarPack|cambiarPais|ecVer|ecObra|conJug|tiCura|tiLes|tiObra)$/;
const sonBoton=a=>SB_DALE.test(a)?'dale':SB_VUELVE.test(a)?'vuelve':SB_ABRE.test(a)?'abre':'';
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-act]');if(!b||b.disabled||b.matches('[aria-selected=true],[aria-current],[aria-pressed=true]'))return;son(sonBoton(b.dataset.act));},true);
addEventListener('load',()=>setTimeout(()=>{if(!AJ.mudo)for(const n of['abre','patea'])sonBaja(n).catch(()=>{});},1500));
function pvFesteja(p,mio){
  const g=p.go[p.go.length-1],t=mio?S.mc.club:p.r,[a,b]=colores(S.teams[t]),P=mio?null:plantel(p.r,S.se.year),x=mio?mcJ(g[1]):(p.ri.on.find(o=>o.x===g[1])||{}).j,nom=x?x[0]:mio?g[1].split('|')[0]:(P[g[1]]||P[0]).n,V=$('.ptd.viv');if(!V)return;
  V.querySelectorAll('.fg').forEach(e=>e.remove());V.insertAdjacentHTML('beforeend',`<div class="fg${mio?'':' c'}" style="--c1:${a};--c2:${b}" role="status"><div class="fg-b"><i class="fj1"></i><i class="fj2"></i><div class="fg-j">${camiseta(t,x&&x[1]||'',!!x&&x[2]==='P',mio?92:64)}</div><div class="fg-t"><strong>${mio?'¡GOOOL!':'Gol de '+esc(nombre(t))}</strong><p><b>${esc(nom)}</b><span>${mTx(g[3])}</span></p></div><div class="fg-r num">${dot(p.h)}<b>${pvRes(p)}</b>${dot(p.a)}</div></div></div>`);
  const f=V.querySelector('.fg');setTimeout(()=>f.classList.add('sale'),mio?2450:1700);setTimeout(()=>f.remove(),mio?2650:1900);
}
function pvPinta(p,n,r){ // solo lo que cambió, para no redibujar todo cada minuto
  const V=$('.ptd.viv'),q=s=>V.querySelector(s);q('.pt-r b').textContent=pvRes(p);q('.pt-r small').textContent=mTx(pvM(p));q('.pt-t i').style.width=p.min/90*100+'%';
  const R=q('.rls');for(const e of p.ev.slice(n)){R.insertAdjacentHTML('afterbegin',pvRel(e,1));while(R.children.length>14)R.lastChild.remove();}
  const z=q('.zona');z.style.left=p.x+'%';z.style.top=p.y+'%';q('.pt-n').innerHTML=pvNum(p);
  pvCon(()=>V.querySelectorAll('.pj[data-k]').forEach(b=>{const k=b.dataset.k,s=b.querySelector('.ener s');if(p.km[k]==null)return;const e=pvPiernas(p,k);s.style.width=e+'%';s.classList.toggle('ba',e<62);if(p.am[k]&&!b.querySelector('.ta'))b.insertAdjacentHTML('beforeend','<i class="ta"></i>');}));
  if(r==='gol'||r==='golr'){const M=q('.pt-m');M.classList.remove('gol','golr');void M.offsetWidth;M.classList.add(r);pvFesteja(p,r==='gol');}
}
/* --- lo que se ve --- */
const PV_I={gol:'<circle cx="12" cy="12" r="8.500"/><path d="M12 8l3.500 2.600-1.300 4.100H9.800L8.500 10.600z"/>',am:'<rect x="7" y="4" width="10" height="15" rx="1.500" fill="#F7D259" stroke="none"/>',ro:'<rect x="7" y="4" width="10" height="15" rx="1.500" fill="#FF6B5E" stroke="none"/>',at:'<path d="M7 12V7.500a1.500 1.500 0 0 1 3 0V6a1.500 1.500 0 0 1 3 0v1a1.500 1.500 0 0 1 3 0v2a1.500 1.500 0 0 1 3 0v5a6 6 0 0 1-6 6h-1a6 6 0 0 1-5-3l-2.500-4"/>',ca:'<path d="M7 8h11l-3-3M17 16H6l3 3"/>',ti:'<path d="M4 20V6h16v14M4 11h16"/>',le:'<path d="M12 5v14M5 12h14"/>',re:'<circle cx="12" cy="13" r="7.500"/><path d="M12 9v4l2.500 2M10 3h4"/>',pi:'<circle cx="10" cy="14" r="5"/><path d="M14 10.500l6-1.500V6h-8.500"/>'};
const pvRel=([m,t,l,h],nu)=>`<div class="rl${t==='gol'?' g':''}${l?' r':''}${nu?' nu':''}"><b class="num">${mTx(m)}</b>${ICO(PV_I[t],19)}<span>${h}</span></div>`;
// lo tuyo siempre en celeste; el local a la izquierda
const pvBar=(p,n,a,b,s='',w=a+b?Math.round(a/(a+b)*100):50,c='es')=>{const L=p.loc;return`<div class="${c}${L?'':' vi'}"><div><b class="num">${L?a:b}${s}</b><span>${n}</span><b class="num">${L?b:a}${s}</b></div><i><u style="width:${L?w:100-w}%"></u></i></div>`;};
const pvNum=p=>{const o=Math.round(p.po/Math.max(1,pvTk(p)))||50,L=p.on.filter(Boolean);return pvBar(p,'Posesión',o,100-o,' %')+pvBar(p,'Tiros',p.ti[0],p.ti[1])+pvBar(p,'Al arco',p.ar[0],p.ar[1])+(p.st==='fin'?'':pvBar(p,'Piernas',pvCon(()=>Math.round(L.reduce((s,k)=>s+pvPiernas(p,k),0)/Math.max(1,L.length))),Math.round(92-31*p.min/90),' %'));};
const pvLug=f=>mcSlots(f).map(s=>[s[1],s[2]]);
const pvCab=(b,t,der='')=>`<header class="pt-cab">${b?`<button class="casa" data-act="${b}" aria-label="Volver">${ICO(b==='pvInicio'?'<path d="M4 11l8-7 8 7"/><path d="M6 10v10h12V10"/><path d="M10 20v-6h4v6"/>':'<path d="M15 5l-7 7 7 7"/>',22)}</button>`:''}${t[0]==='<'?t:`<span>${t}</span>`}${der}</header>`;
const pvRes=p=>p.loc?p.gm+' - '+p.gr:p.gr+' - '+p.gm;
// el nombre de la copa entra entre la casita y el marcador: más chico si es largo, en dos renglones si es muy largo
const pvComN=c=>nomComp(c).replace(/^(CONMEBOL|UEFA|CONCACAF|CAF|AFC|OFC) /,'').replace(/^Copa (de la |de |del )?/,'').replace(/^(Promoción|Playoffs?|Repechaje|Liguilla|Reducido)\b.*/,'$1'),pvTit=p=>{const n=S.se.ligas[p.c]?'Fecha '+p.f:pvComN(p.c);return`<span class="pz"><b class="${n.length>12?'pz2':n.length>8?'pz1':''}">${esc(n)}</b><i>${p.n?'Neutral':p.loc?'Local':'Visitante'}</i></span>`;},pvBt=(a,t,d)=>`<button class="pzb" data-act="${a}">${t}${ICO(d,16)}</button>`;
function pvMarca(p){
  const t=S.mc.club,pre=p.st==='pre',e=mcEs(),z=pvCruce(e,p.re),pos=q=>{const x=mcPos(q);return x?x[0]+'.º, ':'';},id=(k,c)=>`<small${c?` class="${c>0?'bi':'ma'}"`:''}>${IDEAS[k][0].toLowerCase()}</small>`;
  const lado=(q,k,c,d)=>{const x=`<div><b class="${nombre(q).length>15?'xl':nombre(q).length>10?'l':''}">${esc(nombre(q))}</b>${pre?`<small>${pos(q)}</small>${id(k,c)}<span class="mc-fo">${mcForma(q)}</span>`:''}</div>`;return`<div class="pt-e${d?' d':''}">${d?x+dot(q):dot(q)+x}</div>`;};
  const R=pre?`<em>vs.</em>${p.ida?`<small>Ida ${p.loc?p.ida.join(' - '):p.ida[1]+' - '+p.ida[0]}</small>`:''}`:`<b class="num">${pvRes(p)}</b><small class="num">${p.st==='fin'?'Final':p.ent&&p.pa?'Entretiempo':mTx(pvM(p))}</small>`;
  const A=d=>lado(t,e,z,d),B=d=>lado(p.r,p.re,0,d);return`<div class="pt-m">${p.loc?A(0):B(0)}<div class="pt-r">${R}</div>${p.loc?B(1):A(1)}${p.st==='viv'?`<div class="pt-t"><i style="width:${p.min/90*100}%"></i></div>`:''}</div>`;
}
const pvJug=(t,j,x,y,w,ex='',at='')=>`<div class="ju pj" style="left:${x}%;top:${y}%"${at}>${camiseta(t,j[1]||'',j[2]==='P',w)}${jugNom(j,false)}${ex}</div>`;
const pvEner=(p,k)=>{const e=pvPiernas(p,k);return`<u class="ener"><s class="${e<62?'ba':''}" style="width:${e}%"></s></u>${p.am[k]?'<i class="ta"></i>':''}${p.les.includes(k)?'<i class="ta le">+</i>':''}`;};
function vPv(){
  const p=ui.pvf||pvA(),t=p.loc?p.h:p.a;if(p.st==='fin')return vPvFin(p,t);return pvCon(()=>p.st==='pre'?vPvPre(p,t):ui.pvc?vPvCam(p,t):vPvViv(p,t));
}
function vPvPre(p,t){
  const L=pvLug(p.fo),M=pvLug(p.rf),sl=mcSlots(p.fo),lin=q=>{const a=[],b=p.ri.on.filter(o=>o.j[2]===q).map(o=>o.j[5]);p.on.forEach((k,i)=>{if(k&&sl[i][0]===q)a.push(p.r0[i]);});const m=l=>l.length?Math.round(l.reduce((x,y)=>x+y,0)/l.length):0;return[m(a),m(b)];};
  return`<div class="ptd pre">${pvCab('pvSale',pvTit(p),pvBt('pvYa','Solo el resultado','<path d="M6 5l10 7-10 7zM19 5v14"/>'))}${pvMarca(p)}<div class="cancha">${CANCHA}${p.on.map((k,i)=>k&&mcJ(k)?pvJug(t,mcJ(k),p.loc?L[i][0]*.5+.5:99.5-L[i][0]*.5,p.loc?L[i][1]:100-L[i][1],30):'').join('')}${p.ri.on.map((o,i)=>pvJug(p.r,o.j,p.loc?99.5-M[i][0]*.5:M[i][0]*.5+.5,p.loc?100-M[i][1]:M[i][1],30)).join('')}</div>
<footer class="pt-pie"><div class="pt-cs">${[['Arco','P'],['Defensa','D'],['Medio','M'],['Ataque','A']].map(([n,q])=>{const[a,b]=lin(q);return pvBar(p,n,a,b,'',Math.max(8,Math.min(92,50+(a-b)*2.2)),'pt-c');}).join('')}</div><button class="btn" data-act="pvEq">Cambiar el equipo</button><button class="btn prim" data-act="pvIr">Empezar el partido</button></footer></div>`;
}
function vPvViv(p,t){
  const L=pvLug(p.fo),seg=(a,o,s)=>o.map(([v,n])=>`<button data-act="${a}" data-v="${v}" aria-pressed="${v===s}">${n}</button>`).join('');
  return`<div class="ptd viv">${pvCab('pvInicio',pvTit(p),pvBt('pvFin','Ir al final','<path d="M5 6l7 6-7 6zM13 6l7 6-7 6z"/>'))}${pvMarca(p)}<div class="pt-3"><section class="mc-p"><h2>El partido</h2><div class="rls">${p.ev.slice(-14).reverse().map(e=>pvRel(e)).join('')}</div></section><div class="cancha">${CANCHA}<i class="zona" style="left:${p.x}%;top:${p.y}%"></i>${p.on.map((k,i)=>k&&mcJ(k)?pvJug(t,mcJ(k),L[i][0],L[i][1],30,pvEner(p,k),` data-k="${esc(k)}"`):'').join('')}</div><section class="mc-p"><h2>Los números</h2><div class="pt-n">${pvNum(p)}</div></section></div>
<footer class="pt-pie vivo"><button class="btn${p.pa?' prim':''}" data-act="pvPau">${p.pa?p.ent?'Segundo tiempo':'Seguir':'Pausa'}</button><button class="btn" data-act="pvCam"${p.cam?'':' disabled'}>${p.cam?`Cambios, ${p.cam===1?'queda 1':'quedan '+p.cam}`:'Sin cambios'}</button><div class="seg der">${seg('pvAct',[[-1,'Defender'],[0,'Normal'],[1,'Atacar']],p.act)}</div></footer></div>`;
}
/* Los cambios son un borrador (ui.pvc.on): se prueba todo lo que quieras y recién valen al volver al partido */
function pvBorra(p,ls){const i=ls?p.on.findIndex(k=>k&&p.les.includes(k)):-1;ui.pvc={on:p.on.slice(),vac:p.vac.slice(),i:i<0?null:i,les:i>=0};}
const pvEntran=(p,X)=>X.on.filter(k=>k&&!p.on.includes(k)),pvSalen=(p,X)=>p.on.filter(k=>k&&!X.on.includes(k)),pvTocado=(p,X)=>X.on.some((k,i)=>k!==p.on[i]);
function pvPone(p,X,i,k){const on=X.on.slice();on[i]=k;return on.filter(k=>k&&!p.on.includes(k)).length<=p.cam?on:null;}
function pvConfirma(p){
  const X=ui.pvc;ui.pvc=null;if(!X||!pvTocado(p,X))return;const E=pvEntran(p,X),F=pvSalen(p,X),par=E.map(k=>{const q=p.on[X.on.indexOf(k)],i=F.indexOf(q);return[k,i>=0?F.splice(i,1)[0]:null];});
  for(const x of par)if(!x[1])x[1]=F.shift();p.on=X.on;p.vac=X.vac;for(const[k,q]of par){p.sa[q]=p.min;pvEntra(p,k,p.min);p.cam--;pvDi(p,'ca',0,`Entra <b>${pvAp(k)}</b> por ${pvAp(q)}`);}pvR0(p);guardar();
}
// por qué rinde menos: el puesto que tiene y el que le pide ese lugar
const puNota=(j,c)=>{const n=puLejos(j,c);return n>1?`<b>${esc(apellidoJ(j[0],j[3]))}</b> es ${puTx(j).toLowerCase()}. De ${PUS[c][1].toLowerCase()} rinde ${n} menos`:'';};
function vPvCam(p,t){
  const L=pvLug(p.fo),sl=mcSlots(p.fo),X=ui.pvc,s=X.i==null?null:X.on[X.i],pu=X.i==null?null:sl[X.i][3],E=pvEntran(p,X),F=pvSalen(p,X),q=p.cam-E.length,nv=j=>Math.round(pu!=null?mcRinde(j,pu):j[5]),
    B=[...F.map(mcJ).filter(Boolean),...pvBanco(p,pu).filter(j=>!X.on.includes(jk(j)))],nota=s&&mcJ(s)?puNota(mcJ(s),pu):'';
  const tx=X.les&&s&&p.les.includes(s)?`Se lesionó <b>${pvAp(s)}</b>. Elegí quién entra`:s?(nota?nota+'. ':'')+'Tocá al que entra, o a otro de la cancha para cambiarlos de lugar':E.length?`${E.length===1?'Entra':'Entran'} <b>${lista(E.map(pvAp))}</b> por ${lista(F.map(pvAp))}`:pvTocado(p,X)?'Cambiaste jugadores de lugar':'Tocá al que sale. Nada vale hasta que vuelvas al partido';
  return`<div class="ptd cam2">${pvCab('',q>0?`Cambios, ${q===1?'queda 1':'quedan '+q} de 5`:'No te quedan más cambios',`<div class="pt-mm">${dot(p.h)}<b class="num">${pvRes(p)}</b>${dot(p.a)}<small class="num">${p.ent?'Entretiempo':mTx(pvM(p))}</small></div>`)}<div class="pt-2"><div class="cancha">${CANCHA}${X.on.map((k,i)=>{const j=k&&mcJ(k),nu=k&&E.includes(k);return`<button class="ju pj${i===X.i?' sal':''}${nu?' nue':''}${j?'':' hue'}" style="left:${L[i][0]}%;top:${L[i][1]}%" data-act="pvS" data-v="${i}" aria-pressed="${i===X.i}">${j?camiseta(t,j[1]||'',j[2]==='P',32)+jugNom(j,false)+(nu?`<u class="ener"><s style="width:${Math.round(mcEn(k))}%"></s></u>`:pvEner(p,k))+jugNv(Math.round(mcRinde(j,sl[i][3])))+puFuera(j,sl[i][3]):X.vac.includes(i)?'<span>Expulsado</span>':'<span>Vacío</span>'}</button>`;}).join('')}</div><section class="mc-p"><h2>${s?PUS[pu][1]:'El banco'}</h2><div class="cbs">${B.map(j=>{const k=jk(j),sa=F.includes(k),no=X.i==null||!s||!pvPone(p,X,X.i,k);return`<button class="cb${sa?' sale':''}" data-act="pvE" data-v="${esc(k)}"${no?' disabled':''}>${puj(j)}<span class="${apellidoJ(j[0],j[3]).length>10?'l':''}">${esc(apellidoJ(j[0],j[3]))}${sa?'<small>Sale</small>':''}</span><b class="nv ${nvC(nv(j))}">${nv(j)}</b></button>`;}).join('')}</div></section></div><footer class="pt-pie"><p>${tx}</p>${pvTocado(p,X)?'<button class="btn" data-act="pvDes">Deshacer</button>':''}<button class="btn prim" data-act="pvNo">Volver al partido</button></footer></div>`;
}
function pvCopa(p){ // cómo quedó la llave
  const c=S.se.copas[p.c],t=S.mc.club;if(!c)return'';for(const R of(c.ko||[]).slice().reverse())if(R)for(const x of R.ties)if(!x.bye&&(x.a===t&&x.b===p.r||x.b===t&&x.a===p.r)){if(!x.w)return'La llave se define en la vuelta.';const g=x.w===t,q=x.pen&&(x.a===t?x.pen:[x.pen[1],x.pen[0]]);
    return c.champ===t?`¡Campeones de ${esc(nomComp(p.c))}!${q?` ${q[0]} a ${q[1]} en los penales.`:''}`:g?`Pasaron de ronda${q?`, ${q[0]} a ${q[1]} en los penales`:''}.`:`Quedaron afuera${q?`, ${q[0]} a ${q[1]} en los penales`:''}.`;}
  return'';
}
function vPvFin(p,t){
  const d=p.gm-p.gr,dif=S.teams[t].lv-S.teams[p.r].lv,cop=pvCopa(p),N=Object.entries(p.no||{}).filter(([k])=>mcJ(k)).sort((a,b)=>b[1]-a[1]),fa=(p.fa||[]).filter(f=>mcJ(f[0])),P=plantel(p.r,S.se.year);
  const s=(k,i)=>p.ro.some(r=>r[0]===k)?'Expulsado':p.les.includes(k)?'Se lesionó':!i?'La figura':p.en[k]>0&&(p.gx||{})[k]?'Entró y la metió':p.no[k]<5.2?'Le costó':'';
  const fr=cop||(d>0?dif<-4?'Le ganaron a uno mejor. Se habla de ustedes toda la semana.':'Tres puntos y a pensar en el próximo.':d?dif>4?'Era para ganarlo. La hinchada se fue caliente.':'No se dio. Hay que levantar la cabeza.':dif<-4?'Un punto que vale.':'Un punto para cada uno.');
  const rep=ui.pvf===p&&tiPuede();
  return`<div class="ptd fin">${pvCab('',pvTit(p),'<button class="btn prim" data-act="pvSeg">Seguir</button>')}${pvMarca(p)}<div class="pt-3 f"><section class="mc-p"><h2>Los goles</h2><div class="rls">${p.go.map(g=>pvRel([g[3],'gol',g[0],g[0]?esc((P[g[1]]||P[0]).ap):pvAp(g[1])])).join('')||'<p class="pt-f">No hubo goles.</p>'}</div><p class="pt-f">${fr}</p>${fa.map(([k,n,x])=>`<p class="pt-f"><b>${pvAp(k)}</b> se pierde ${n===1?'el próximo partido':'dos partidos'} por ${x}.</p>`).join('')}</section><section class="mc-p"><h2>Tus jugadores</h2><div class="nts">${N.map(([k,n],i)=>{const j=mcJ(k),x=s(k,i);return`<div class="nt">${pue(j[2])}<span>${pvAp(k)}${x?`<small>${x}</small>`:''}</span><b class="num ${n>=7?'bi':n<5.5?'ma':''}">${n.toFixed(1).replace('.',',')}</b></div>`;}).join('')}</div></section><section class="mc-p"><h2>Los números</h2>${pvNum(p)}</section></div>${rep?`<footer class="pt-pie rep">${tiBot('tiRep','jugarlo de nuevo',`Vale el resultado nuevo. Te ${tiQueda()===1?'queda 1':'quedan '+tiQueda()} de los ${TI_REP} de este año`)}</footer>`:''}</div>`;
}
function pvAct(a,v){
  const p=pvA();
  sonCtx();if(a==='pvSeg'){pvSigue();guardar();return true;}if(!p)return true;
  switch(a){
    case'pvSale':delete S.mc.pv;ui.tab='mcSem';guardar();return true;
    case'pvEq':delete S.mc.pv;ui.tab='mcEq';ui.estT='once';ui.mcSel=null;guardar();return true;
    case'pvIr':p.st='viv';p.pa=0;sonCtx();son('pito');guardar();return true;
    case'pvYa':pvSolo(p);pvCierra();pvSigue();guardar();return true;
    case'pvFin':pvSolo(p);ui.pvf=pvCierra();sonFinal();return true;
    case'pvInicio':p.pa=1;ui.tab='inicio';guardar();return true;
    case'pvPau':p.pa=p.pa?0:1;if(!p.pa&&p.ent){p.ent=0;son('pito');}return true;
    case'pvAct':p.act=+v;return true;
    case'pvCam':pvBorra(p);return true;
    case'pvNo':pvCon(()=>pvConfirma(p));return true;
    case'pvDes':pvBorra(p);return true;
    case'pvS':{const X=ui.pvc,i=+v;if(X.i===i)X.i=null;else if(X.i!=null&&(X.on[X.i]||X.on[i])){[X.on[i],X.on[X.i]]=[X.on[X.i],X.on[i]];X.vac=X.vac.map(q=>q===i?X.i:q===X.i?i:q);X.i=null;}else if(X.on[i])X.i=i;return true;}
    case'pvE':{const X=ui.pvc,on=X.i==null?null:pvPone(p,X,X.i,v);if(on){X.on=on;X.i=null;const q=on.findIndex(k=>k&&p.les.includes(k));if(X.les&&q>=0)X.i=q;}return true;}
  }return false;
}
document.addEventListener('visibilitychange',()=>{const p=pvA();if(document.hidden&&p&&p.st==='viv'&&!p.pa&&$('.ptd.viv')){p.pa=1;guardarYa();render();}});
