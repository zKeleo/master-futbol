/* ---------- lo que viene de afuera ----------
   Un paquete o una partida que llega por archivo o link es de otra persona: solo datos, nunca código. Antes de usarlo se limpia todo el texto (sin < > " ` ni caracteres raros,
   tampoco en las claves) y de las imágenes quedan solo las que vienen adentro. Los links de afuera se sacan: avisarían a ese sitio cada vez que alguien abre el juego. */
const SEG_MAX=6e7,SEG_IMG=/^data:image\/(?:png|webp|jpeg|gif);base64,[A-Za-z0-9+/=]+$/,SEG_TX={'<':'‹','>':'›','"':'”','`':'’'};
const segTx=s=>/[<>"`\u0000-\u001f\u007f\u2028\u2029]/.test(s)?s.replace(/[<>"`]/g,c=>SEG_TX[c]).replace(/[\u0000-\u001f\u007f\u2028\u2029]/g,' '):s;
function segLimpia(o,n=0){
  if(typeof o==='string'){if(/^\s*(data|https?|javascript|blob|file):/i.test(o))return SEG_IMG.test(o)&&o.length<2e6?o:'';return segTx(o);}
  if(!o||typeof o!=='object')return o;if(n>40)return null;
  if(Array.isArray(o))return o.map(x=>segLimpia(x,n+1));
  const r={};for(const k of Object.keys(o)){if(k==='__proto__'||k==='constructor'||k==='prototype')continue;r[segTx(k)]=segLimpia(o[k],n+1);}return r;
}
