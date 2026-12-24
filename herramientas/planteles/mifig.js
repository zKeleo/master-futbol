/* ---------- los personajes ----------
   Los dibujos salen de Nano Banana (los generó el usuario): 16 futbolistas, los técnicos, el debut, la oficina y los pibes de la prueba, todos con la
   ropa en blanco. per/recorta.py los separa en capas: abajo va el color del club recortado con un trazo (FIG_T), encima la sombra de la ropa
   (per/ropa.webp, la misma para los 16) y encima la cabeza y los brazos (per/f0..f15.webp). Así cualquiera usa la camiseta de cualquier club.
   Las cajas miden 300x480. vb viene en las medidas del dibujo viejo (270x316) y figVb lo pasa a las nuevas. */
/*TRAZOS*/
const FIG_N=16,FIG_DT=8,FIG_VIEJA=[0,2,6,4,15,5,3,7],FIG_DTV=[3,0,2,1,3,0,0,3],figI=(n,w=300,h=480)=>`<image href="per/${n}.webp" width="${w}" height="${h}"/>`;
let figN=0;
const figVb=v=>{const[x,y,w,h]=v.split(' ').map(Number),k=1.15;return[(x-135)*k+150,(y-41)*k+14,w*k,h*k].map(n=>+n.toFixed(1));};
const figLum=c=>{const h=c.replace('#',''),f=h.length===3?[...h].map(x=>x+x).join(''):h,n=i=>parseInt(f.slice(i,i+2),16);return(n(0)*.3+n(2)*.59+n(4)*.11)/255;};
// el dibujo de la camiseta de frente: franjas, o lisa con el cuello y los puños del otro color
const figPat=(fr,b,x0=30,x1=270,w=22,g=22)=>fr?Array.from({length:Math.ceil((x1-x0)/(w+g))},(_,i)=>`<rect x="${x0+i*(w+g)}" width="${w}" height="700" fill="${b}"/>`).join(''):`<path d="M101 172C111 199 130 212 150 212S189 199 199 172L189 160C182 187 169 199 150 199S118 187 111 160Z M4 311L68 321V342L0 334Z M296 311L232 321V342L300 334Z" fill="${b}"/>`;
const figNum=(n,x,y,t,a,b,fr)=>{const cl=!fr&&figLum(a)>.62;return`<text x="${x}" y="${y}" text-anchor="middle" style="font:800 ${t}px/1 var(--tit)" ${cl?`fill="${figLum(b)<.5?b:'#16244A'}"`:`fill="#fff"${fr?` stroke="#0B1530" stroke-width="${t*.15}" stroke-linejoin="round" paint-order="stroke"`:''}`}>${n}</text>`;};
const figFondo=(X)=>`<image href="per/fondo.webp" x="${X[0]}" y="${X[1]}" width="${X[2]}" height="${X[3]}" preserveAspectRatio="xMidYMid slice"/>`;
function figCuerpo(cara,ropa,tr,a,b,fr,extra='',es=''){const k='fg'+(++figN);return`<defs><clipPath id="${k}"><path d="${FIG_T[tr]}" clip-rule="evenodd"/></clipPath></defs><path d="${FIG_T[tr]}" fill="${a}" fill-rule="evenodd"/>${extra}<g clip-path="url(#${k})">${tr==='camiseta'?figPat(fr,b):''}</g>${es}${figI(ropa)}${figI(cara)}`;}
/* el futbolista: i qué cara, tid el club, num el número */
const mjFig=(i,tid,num,{vb='0 0 270 316',fondo=true,col=null,arq=false}={})=>{
  const t=tid&&S.teams[tid],[a,b]=arq&&t?['#2E9E6B','#14402F']:t?colores(t):col||['#F2F4F8','#8FA3C9'],fr=!!(t&&!arq&&FRANJAS.has(t.n)),X=figVb(vb),es=t&&mjSrc(tid);
  return`<svg class="mjf" viewBox="${X.join(' ')}" preserveAspectRatio="xMidYMin slice" aria-hidden="true">${fondo?figFondo(X):''}${figCuerpo('f'+(i%FIG_N),'ropa','camiseta',a,b,fr,'',es?`<image href="${es}" x="179" y="216" width="32" height="37"/>`:'')}</svg>`;};
/* el director técnico: campera del color del club */
function dtSvg(i,buzo='#22345F',viv='#A7B2C8',vb='0 0 270 316'){
  const n=i%FIG_DT,X=figVb(vb);return`<svg class="mjf" viewBox="${X.join(' ')}" preserveAspectRatio="xMidYMin slice" aria-hidden="true">${figFondo(X)}${figCuerpo('t'+n,'ropat','campera',buzo,viv,false,n===3?`<path d="${FIG_T.gorra}" fill="${buzo}"/>`:'')}</svg>`;
}
/* --- las escenas, 1344x756 --- */
/* Letras sobre una superficie: cada punto del trazo pasa por f(x,y), así el texto toma la perspectiva del dibujo. x va centrado en 0; y, de 0 (abajo) a -alto */
function figLetras(t,alto,ancho,f,ax=1){
  const T=[...t].map(c=>FIG_L[c]||FIG_L[c.normalize('NFD')[0]]||FIG_L[' ']),W=T.reduce((a,g)=>a+g[0],0),k=alto/100,kx=Math.min(k*ax,ancho/W);let x0=-W/2*kx,d='';
  const P=(x,y)=>{const q=f(x0+x*kx,y*k);return q[0].toFixed(1)+' '+q[1].toFixed(1);};
  for(const g of T){let u=0,v=0;for(const m of g[1].match(/[MLQCZ][^MLQCZ]*/g)||[]){const c=m[0],n=m.slice(1).trim().split(' ').map(Number);if(c==='Z'){d+='Z';continue;}
      if(c==='L'){const N=Math.max(1,Math.ceil(Math.hypot(n[0]-u,n[1]-v)/25));for(let i=1;i<=N;i++)d+='L'+P(u+(n[0]-u)*i/N,v+(n[1]-v)*i/N);}else{d+=c;for(let i=0;i<n.length;i+=2)d+=(i?' ':'')+P(n[i],n[i+1]);}
      u=n[n.length-2];v=n[n.length-1];}x0+=g[0]*kx;}
  return d;
}
// un plano visto en perspectiva: sus cuatro esquinas en el dibujo (arriba izq., arriba der., abajo der., abajo izq.). Devuelve (u,v de 0 a 1) => punto
function figPlano([[a,b],[c,d],[e,g],[h,i]]){
  const X=a-c+e-h,Y=b-d+g-i,p=c-e,q=h-e,r=d-g,s=i-g,D=p*s-q*r,G=(X*s-q*Y)/D,H=(p*Y-X*r)/D,A=c-a+G*c,B=h-a+H*h,K=d-b+G*d,L=i-b+H*i;
  return(u,v)=>{const w=G*u+H*v+1;return[(A*u+B*v+a)/w,(K*u+L*v+b)/w];};
}
const FIG_CART=figPlano([[788.3,162.5],[880.5,179.5],[880.5,230],[789,218.5]]),FIG_BAND=figPlano([[946.5,305.5],[1228,285.5],[1229,316],[946.5,332.5]]);
/* La espalda está medida sobre la imagen de referencia del usuario (docs/ideas-mi-club/idea-debut.jpg), que tiene la misma pose: está girada, así que el
   medio cae a la derecha y los costados se angostan. Cada fila es una altura del dibujo y dice en qué x cae cada borde de franja (FIG_EX, en medidas de la tela) */
const FIG_EX=[-74.25,-60.75,-47.25,-33.75,-20.25,-6.75,6.75,20.25,33.75,47.25],FIG_EY=[[290,630,645,656,672,687,704,718,729,738,745],[306,639,653,665,680,694,711,724,735.5,745,752],[325,646,659,673.5,688.5,703.5,718,731.5,743.5,753,760],[342,650,664,678.5,692,706.7,720,734,745.7,757,763],[385,659,670,680.3,693,707,720.7,734.3,745.8,756.7,763],[412,660,671,680.5,693,707,720.8,734.2,745.3,754,760],[440,660,671,680,692.7,707,721,734,744.7,751.5,757],[465,658,668,677.5,692.3,707,722,736,747,753.3,758],[493,655,665.3,675.3,692,707,722,736.7,749,755,759],[520,653,663,674,691.5,707,722,737,750.5,756.5,760]];
const figCr=(a,b,c,d,t)=>.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t*t*t);
const FIG_ESP=(x,y)=>{const n=FIG_EX.length-1,u=Math.max(0,Math.min(n-.001,(x-FIG_EX[0])/13.5)),i=Math.floor(u),R=FIG_EY,A=r=>{const g=k=>R[r][1+Math.max(0,Math.min(n,k))];return figCr(g(i-1),g(i),g(i+1),g(i+2),u-i);};
  let q=0;while(q<R.length-2&&y>R[q+1][0])q++;const m=k=>Math.max(0,Math.min(R.length-1,k)),t=(y-R[q][0])/(R[q+1][0]-R[q][0]),a=A(q),b=A(q+1),h=R[q+1][0]-R[q][0],ma=(b-A(m(q-1)))/(R[q+1][0]-R[m(q-1)][0]||1)*h,mb=(A(m(q+2))-a)/(R[m(q+2)][0]-R[q][0]||1)*h,z=t*t*t,w=t*t;
  return[(2*z-3*w+1)*a+(z-2*w+t)*ma+(-2*z+3*w)*b+(z-w)*mb,y-x*.016];};
// las mangas, cada una con su borde de afuera y su costura, para que las franjas bajen con el brazo
const FIG_MAN=[['M662 306L669 322L675 330L680 340L683.500 350L684.500 362L683 380L679 399L640 394V330Z',[[665.5,322],[655.5,337],[653.5,360],[650,384]],[[673.5,328],[667,341],[663,364],[660.5,386]]],
  ['M762 316L765 334L764.500 350L761.500 370L757 399L786 396V330Z',[[765,322],[774,342],[778,366],[783,392]],[[762,326],[768,345],[772.5,366],[776,392]]]];
const figTira=(A,B,u,v)=>{const m=(q)=>A.map((a,i)=>[a[0]+(B[i][0]-a[0])*q,a[1]+(B[i][1]-a[1])*q]),c=L=>{let d='';for(let i=0;i<L.length-1;i++){const p=L[Math.max(0,i-1)],a=L[i],b=L[i+1],n=L[Math.min(L.length-1,i+2)];d+=`C${[a[0]+(b[0]-p[0])/6,a[1]+(b[1]-p[1])/6,b[0]-(n[0]-a[0])/6,b[1]-(n[1]-a[1])/6,b[0],b[1]].map(z=>z.toFixed(1)).join(' ')}`;}return d;},L=m(u),R=m(v).reverse();return`M${L[0].join(' ')}${c(L)}L${R[0].join(' ')}${c(R)}Z`;};
// el cartel del cuarto árbitro: cuatro cifras de siete luces, en el plano de la pantalla. Devuelve [apagadas, el que entra, el que sale]
const FIG_LED=(en,sa)=>{
  const X=[[.045,.235],[.275,.475],[.55,.735],[.775,.96]],B={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'},o=['','',''],w=.046,g=.078;
  const seg=(c,[x0,x1])=>{const a=x0+w/2,b=x1-w/2,T=.12,M=.51,D=.9,h=(y)=>[[a+.008,y],[a+w*.6,y-g/2],[b-w*.6,y-g/2],[b-.008,y],[b-w*.6,y+g/2],[a+w*.6,y+g/2]],v=(x,p,q)=>[[x,p+.02],[x+w/2,p+g*.7],[x+w/2,q-g*.7],[x,q-.02],[x-w/2,q-g*.7],[x-w/2,p+g*.7]];
    return'M'+({a:()=>h(T),g:()=>h(M),d:()=>h(D),f:()=>v(a,T,M),e:()=>v(a,M,D),b:()=>v(b,T,M),c:()=>v(b,M,D)}[c])().map(q=>FIG_CART(...q).map(z=>z.toFixed(1)).join(' ')).join('L')+'Z';};
  [[en,0],[sa,1]].forEach(([n,i])=>{const t=String(n).slice(-2).padStart(2,' ');[0,1].forEach(k=>{for(const c of'abcdefg')o[(B[t[k]]||'').includes(c)?i+1:0]+=seg(c,X[i*2+k]);});});return o;};
// el debut: tipo 0 castaño, 1 negro, 2 rubio. num y ape van en la espalda; sale es el número del que se va
function figDebut(tipo,tid,num,ape,sale){
  const t=S.teams[tid],[a,b]=colores(t),fr=FRANJAS.has(t.n),k='fd'+(++figN),os=c=>figLum(c)<.09?'#1b2438':c,sh=figLum(a)>.8?a:os(b),la=figLum(a),lb=figLum(b),
    osc=la<lb?a:b,cla=la<lb?b:a,base=fr?cla:a,vivo=fr?osc:b,tin=fr?(Math.abs(la-lb)>.3?cla:'#fff'):la>.62?(lb<.5?b:'#16244A'):Math.abs(la-lb)>.45?b:'#fff',
    luz=sale==null?FIG_LED("",""):FIG_LED(num,sale),
    paño=(x0,x1,y0,y1)=>{const L=[],R=[],o=[],u=[],f=(x,y)=>FIG_ESP(x,y).map(v=>v.toFixed(1)).join(' ');for(let y=y0;y<y1;y+=12)L.push(f(x0,y));for(let x=x0;x<x1;x+=7)u.push(f(x,y1));for(let y=y1;y>y0;y-=12)R.push(f(x1,y));for(let x=x1;x>x0;x-=7)o.push(f(x,y0));return'M'+[...L,...u,...R,...o].join('L')+'Z';};
  // con franjas, la espalda lleva un paño liso detrás del apellido y el número, como en las camisetas de verdad
  const cuerpo=fr?`<path d="${[-60.75,-33.75,-6.75,20.25].map(x=>paño(x,x+13.5,292,516)).join('')}${paño(-33.75,33.75,342.5,441)}" fill="${osc}"/>${FIG_MAN.map(([m,A,B])=>`<path d="${m}" fill="${cla}"/><path d="${figTira(A,B,0,1)}" fill="${osc}"/>`).join('')}`:'';
  return`<svg class="esc-f" viewBox="0 0 1344 756" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><clipPath id="${k}"><path d="${FIG_T.dCam}" clip-rule="evenodd"/></clipPath></defs>
<path d="${FIG_T.dBan}" fill="${a}" fill-rule="evenodd"/><path d="${FIG_T.dCam}" fill="${base}" fill-rule="evenodd"/><g clip-path="url(#${k})">${cuerpo}<path d="M688 309C697 303 725 302 734 309V290H688ZM640 380L648 380.500C660 381.500 671 385.500 681 391L679.500 396.500C669 392 659 389.500 646 388.500L640 388ZM757 389C766 387.500 772 385 777 381.500L790 378V390L779 389.500C773 392.500 766 394.500 756.500 396Z" fill="${vivo}"/></g><path d="${FIG_T.dSho}" fill="${sh}" fill-rule="evenodd"/><path d="${FIG_T.dMed}" fill="${a}" fill-rule="evenodd"/>
<path d="${figLetras('UNO DE LOS NUESTROS',.62,.9,(x,y)=>FIG_BAND(.5+x,.8+y+.03*Math.cos(x*3)),.115)}" fill="${la>.62?(lb<.5?b:'#16244A'):'#fff'}"/>
<g fill="${tin}"><path d="${figLetras(String(num),58,57,(x,y)=>FIG_ESP(x,410+y),1.12)}"/><path d="${figLetras(ape.toUpperCase(),12.5,58,(x,y)=>FIG_ESP(x,434+y),1.02)}"/></g>
${figI('debut',1344,756)}${tipo?`<image href="per/debut${tipo}.webp" x="622" y="216" width="168" height="396"/>`:''}
<path d="${luz[0]}" fill="#DDE6C8" opacity=".1"/><path d="${luz[1]}" fill="#5BF06C"/><path d="${luz[2]}" fill="#FF544A"/></svg>`;
}
/* La campera de salir: cuerpo del color oscuro del club, pecho y vivo de las mangas del claro, y el escudo cosido entre el cierre y la manga.
   Medida sobre las referencias del usuario. pe: el pecho; va: bordes de los vivos; es: dónde va el escudo */
const FIG_CAMP={oPibe:{pe:'M283 338C262 355 246 380 234 405C237 420 234 434 230 447C268 453 310 452 349 450C378 449 402 446 421 441C425 425 427 408 426 393C416 368 394 350 369 336C365 345 352 353 340 353C320 352 299 346 283 338Z',
  va:[[[[264,313],[212,332],[184,352],[166,399],[161,450],[156,501],[158,523],[172,541],[210,565],[260,589]],[[271,324],[226,342],[207,361],[189,399],[180,450],[176,493],[177,516],[197,534],[235,557],[268,574]]],[[[371,319],[415,339],[433,360],[452,407],[470,458],[482,482],[500,503],[523,528]],[[369,326],[411,346],[425,364],[445,407],[463,458],[474,485],[493,511],[518,540]]]],es:[390,403,44,50]},
 rPibe:{pe:'M594 347C566 371 543 403 529 431C531 449 527 466 521 482C570 488 620 487 667 485C702 484 736 480 767 474C772 455 775 438 775 421C764 388 737 361 706 344C701 358 686 374 667 375C638 374 612 362 594 347Z',
  va:[[[[566,304],[505,331],[473,353],[451,396],[438,441],[428,500],[422,558],[430,590],[452,609],[520,622],[590,625]],[[574,318],[519,345],[495,365],[473,402],[460,446],[449,500],[443,552],[451,573],[471,588],[530,600],[592,603]]],[[[709,312],[752,331],[779,346],[797,373],[809,412],[823,460],[836,507],[849,538],[855,578],[840,600],[812,612]],[[707,319],[748,339],[771,354],[787,379],[799,415],[812,462],[825,510],[836,541],[840,574],[828,589],[806,598]]]],es:[723,431,52,59]}};
const figCampera=(tr,t)=>{const[a,b]=colores(t),es=mjSrc(t.id),k='fo'+(++figN),A=figLum(a)<figLum(b),c=A?a:b,l=A?b:a,C=FIG_CAMP[tr],[x,y,w,h]=C.es;
  return`<defs><clipPath id="${k}"><path d="${FIG_T[tr]}" clip-rule="evenodd"/></clipPath></defs><path d="${FIG_T[tr]}" fill="${figLum(c)<.12?'#2A2B2E':c}" fill-rule="evenodd"/><g clip-path="url(#${k})" fill="${l}"><path d="${C.pe}"/><path d="${C.va.map(([A,B])=>figTira(A,B,0,1)).join('')}"/></g>${es?`<image href="${es}" x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" transform="matrix(.9 -.07 .06 1 ${x} ${y})"/>`:''}`;};
const figEsc=(d)=>`<svg class="esc-f" viewBox="0 0 1344 756" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${d}</svg>`;
// las escenas con otro futbolista son la misma más un parche con la cabeza y las manos: 0 castaño, 1 negro con rulos, 2 rubio
const figParche=(n,[x,y,w,h])=>`<image href="per/${n}.webp" x="${x}" y="${y}" width="${w}" height="${h}"/>`,FIG_PREN={0:0,2:1,3:2};
// la oficina: el pibe con la campera del club y su representante
const figOficina=(tid,tipo=0)=>figEsc(figCampera('oPibe',S.teams[tid])+figI('oficina',1344,756)+(tipo?figParche('oficina'+tipo,[230,110,370,560]):''));
// la conferencia de prensa: atrás, el panel con el escudo del club. Las caras de FIG_PREN tienen su escena sentada; las otras van de frente, detrás de la misma mesa
function figPrensa(tid,cara=0){
  const T=S.teams[tid],es=mjSrc(tid),k='fp'+(++figN),[a,b]=colores(T),P=[];if(es)for(let f=0;f<4;f++)for(let c=-1;c<8;c++)P.push(`<image href="${es}" x="${c*196+(f%2?98:0)}" y="${18+f*122}" width="72" height="80"/>`);
  const e=FIG_PREN[cara%FIG_N];if(e==null)return figEsc(`<defs><linearGradient id="${k}" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#17294F"/><stop offset="1" stop-color="#22375F"/></linearGradient></defs><rect width="1344" height="700" fill="url(#${k})"/><g opacity=".92">${P.join('')}</g><g transform="translate(441 62) scale(1.54)">${figCuerpo('f'+cara%FIG_N,'ropa','camiseta',a,b,FRANJAS.has(T.n),'',es?`<image href="${es}" x="179" y="216" width="32" height="37"/>`:'')}</g>${figI('mesa',1344,756)}`);
  return figEsc(`${figCampera('rPibe',T)}${figI('prensa',1344,756)}${e?figParche('prensa'+e,[545,65,265,605]):''}${es?`<defs><clipPath id="${k}"><path d="${FIG_T['rFon'+(e||'')]}" clip-rule="evenodd"/></clipPath></defs><g clip-path="url(#${k})" opacity=".92">${P.join('')}</g>`:''}`);
}
// un pibe de la prueba, de cuerpo entero
const figPibe=(j,a)=>{const w=FIG_T['p'+j+'w'];return`<svg viewBox="0 0 ${w} 580" aria-hidden="true"><path d="${FIG_T['p'+j]}" fill="${a}" fill-rule="evenodd"/>${figI('p'+j,w,580)}</svg>`;};
