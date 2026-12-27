/* ---------- los escudos de colores ----------
   Para los clubes sin imagen. La tela es la misma de la camiseta (kitT y KIT_P, los 23 estilos definidos una sola vez), recortada en una de seis siluetas.
   La silueta sale del club y no cambia. Las lisas llevan el segundo color en el borde, arriba o en la punta. El borde claro mide siempre lo mismo en pantalla
   y las lisas suman las iniciales recién cuando el escudo es grande (40 px): las demás ya se reconocen por la tela. El tamaño lo pone cada pantalla en .dot, como siempre. */
const EM_F=['M4 4H48V30C48 43 39 51 26 57C13 51 4 43 4 30Z', // el clásico
  'M4 4H48V41C48 47 45 49.500 39 50.500C32 51.500 28.500 53 26 57C23.500 53 20 51.500 13 50.500C7 49.500 4 47 4 41Z', // recto, que cierra en una punta suave
  'M26 3C32 7 40 8 48 6V31C48 44 38 52 26 57C14 52 4 44 4 31V6C12 8 20 7 26 3Z', // con las ondas arriba
  'M12 4H40L48 12V40L26 57L4 40V12Z', // cortado en ocho
  'M26 3C40 3 49 14 49 30S40 57 26 57S3 46 3 30S12 3 26 3Z', // ovalado
  'M4 4H48L45 34C43 44 35 51 26 57C17 51 9 44 7 34Z'], // de banderín
  EM_C=new Map(),EM_Y=[30,29,30,30,31,28];
// lo que hace falta para dibujarlo sin el club a mano (las tarjetas de las partidas guardadas): estilo, tercer color, silueta, detalle e iniciales
const escQ=t=>{const k=kitT(t),h=hash(t.id+'|'+t.p+'|'+(t.s||''));return[k.e,k.c||'',h%6,(h>>4)%3,t.s||sigla3(t.n)].join('|');},escVa=t=>!t.sel&&(!!t.k||!!(S&&S.mm)),escCol=t=>escVa(t)?[...colores(t),escQ(t)]:colores(t); // las partidas de antes (sin k) siguen con el escudito de siempre
// el escudo de colores guardado suelto: con lo que hace falta para dibujarlo, o solo los dos colores de antes
const escSu=(c,st='')=>c[2]?escDib(c.map(x=>esc(''+x)),st):`<i class="dot" style="--c1:${esc(c[0])};--c2:${esc(c[1])}"></i>`;
function sigla3(n){const w=n.normalize('NFD').replace(/[^A-Za-z0-9 ]/g,'').toUpperCase().split(' ').filter(x=>x&&!/^(DE|DEL|LA|EL|LOS|LAS|FC|CF|CD|AC|SC|CLUB)$/.test(x));return(w.length>2?w.slice(0,3).map(x=>x[0]).join(''):w[0]||'').slice(0,3);}
function escDib([a,b,q=''],st=''){
  const key=[a,b,q].join();let s=EM_C.get(key);
  if(!s){let[e='l',c='',f=-1,v=0,sg='']=q.split('|');if(!KIT_P[e])e='l';f=+f;if(!(f>=0&&f<6))f=hash(a+b)%6;const k={e,a,b,c:c||b},P=EM_F[f],lisa=e==='l',fino='rgftoc'.includes(e)?66:62;
    const tela=lisa?[`<path d="${P}" fill="none" stroke="${b}" stroke-width="11"/>`,`<path d="M0 0H52V17H0Z" fill="${b}"/>`,`<path d="M0 60V38L26 47L52 38V60Z" fill="${b}"/>`][v]:kitSvg(k,(u,w)=>[26+u*.3,3+54*w],-90,90,fino);
    // las iniciales van en el segundo color si se lee sobre la tela; si no, en claro u oscuro
    const Y=x=>figLum('#'+figHex(x)),con=(x,y)=>(Math.max(x,y)+.05)/(Math.min(x,y)+.05),tx=con(Y(a),Y(b))>=2.6?b:Y(a)>.5?'#0B1530':'#F2F4F8',y=v===1?41:v===2?28:EM_Y[f]+5;
    s=`<svg viewBox="0 0 52 60" aria-hidden="true"><path class="em-b" d="${P}"/><g clip-path="url(#em${f})"><path d="${P}" fill="${a}"/>${tela}</g>${lisa&&sg?`<text x="26" y="${y}" fill="${tx}"${v?'':` style="font-size:${f===5?12:13.5}px"`}>${esc(sg)}</text>`:''}</svg>`;
    if(EM_C.size>4000)EM_C.clear();EM_C.set(key,s);}
  return`<i class="dot esm"${st}>${s}</i>`;
}
// los seis recortes van una sola vez en la página, no en cada escudo
function escDefs(){if(!document.getElementById('emD'))document.body.insertAdjacentHTML('beforeend',`<svg id="emD" width="0" height="0" style="position:absolute" aria-hidden="true"><defs>${EM_F.map((d,i)=>`<clipPath id="em${i}"><path d="${d}"/></clipPath>`).join('')}</defs></svg>`);}
