/* Mi jugador: el lienzo donde se juega la jugada. Pinta cancha, arco, futbolistas y pelota en un solo canvas.
   mjLienzo(canvas,{P,cancha,red,palos,W,H}) -> {pinta(J,t,[cx,cy,zoom],{trazos}),mide(),ms} */
window.mjLienzo=(cv,{P,cancha,red,palos,W=844,H=390,HM=H,PB=P})=>{
  const g=cv.getContext('2d',{alpha:false}),{futbolista,sombra,sombraP,pelota,campo,lee,pin}=mj2d,cl=mjMueve.cl;
  let asp=H/W;const fondo=campo(cancha,W,HM,HM!==H?2.900:2.400),r0=lee(red(P)),po=lee(palos(P));let esc=1,cal=1,ms=0,ult=null;
  // nitidez: la de la pantalla, con tope; si el aparato no llega, primero saca los pliegues y otros detalles finos y después baja un escalón
  const mide=(k=1)=>{if(HM!==H){const b=cv.getBoundingClientRect();if(b.width){asp=b.height/b.width;k=b.width/W;}}esc=Math.min(2.200,(window.devicePixelRatio||1)*k)*cal;const w=Math.round(W*esc),h=Math.round(W*asp*esc);mide.k=k;if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;if(ult)pinta(...ult);}};
  function pinta(J,t,[cx,cy,z],{antes,anillo}={}){
    ult=[J,t,[cx,cy,z],{antes,anillo}];const t0=performance.now(),w=W/z,h=W*asp/z,x=cl(cx-w/2,0,Math.max(0,W-w)),y=cl(cy-h/2,0,Math.max(0,HM-h)),k=cv.width/W*z;
    g.setTransform(k,0,0,k,-x*k,-y*k);fondo(g,[x,y,x+w,y+h]);
    const E=mjMueve.escena(J,P,t,[x-16,y-8,x+w+16,y+h+(PB===P?44:190)]),d=J.red?t-J.red.t:-1;
    pin(g,d>0&&d<1.500?lee(red(P,{y:J.red.y,z:J.red.z,a:.900*Math.exp(-d*3)*Math.cos(d*8.500)*cl(d/.050)})):r0);
    const bo=()=>{if(E.es){const L=[],D=[];E.es.p.forEach((p,i,q)=>{const a=q[Math.max(0,i-1)],b=q[Math.min(5,i+1)],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1,v=p[2]*.200*(1-i/5);L.push([p[0]-(b[1]-a[1])/m*v,p[1]+(b[0]-a[0])/m*v]);D.unshift([p[0]+(b[1]-a[1])/m*v,p[1]-(b[0]-a[0])/m*v]);});g.fillStyle='rgba(255,255,255,'+(E.es.k*.240).toFixed(2)+')';g.beginPath();L.concat(D).forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.fill();}pelota(g,PB,E.b);};
    if(E.den){sombraP(g,PB,E.b);bo();}pin(g,po);
    antes?.(g);
    for(const j of E.L){if(j.yo&&anillo)anillo(g,j);sombra(g,P,j);}if(!E.den)sombraP(g,PB,E.b);
    let hecho=E.den;for(const j of E.L){if(!hecho&&E.eb<=j.e){bo();hecho=1;}futbolista(g,P,j);}if(!hecho)bo();
    ms+=(performance.now()-t0-ms)*.100;return E;
  }
  mide();return{pinta,mide,g,get asp(){return asp;},get ms(){return ms;},baja(){if(!mj2d.liviano){mj2d.liviano=true;return;}if(cal>.500){cal-=.200;mide(mide.k);}},get cal(){return cal;}};
};
