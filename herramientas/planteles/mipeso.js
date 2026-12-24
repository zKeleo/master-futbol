/* ---------- lo que decidís pesa ----------
   Solo en Mi club (Mi jugador queda como estaba). Tres cosas arriba de los goles esperados de pvTasas:
   1. Atacar y defender mueven bastante más que antes, y cansan distinto. Cuánto arriesgás depende de cómo juega el rival.
   2. Desde el 65, el rival también reacciona: si pierde manda gente arriba y si gana se mete atrás (pvAnimo). Se avisa en el relato.
   3. El que entra fresco por uno cansado empuja un rato: arriba se nota en los goles a favor y atrás en los goles en contra (pvFresco). Si es flojo, casi nada.
      Los cambios del rival también lo refrescan a él.
   Medido con mide_peso.py. */
const PESO_AC=[[.60,.60,.85],[1,1,1],[1.42,1.50,1.25]],PESO_PU={P:[0,0],D:[.1,1],M:[.55,.5],A:[1,.1]};
const pvAnimo=p=>{const d=p.gm-p.gr;return S.mj||p.min<65||!d||Math.abs(d)>3?0:d>0?1:-1;};
function pvFresco(p){
  const sl=mcSlots(p.fo),lv=S.teams[S.mc.club].lv;let f=0,c=0;
  p.on.forEach((k,i)=>{const e=k&&p.en[k];if(!e||p.r0[i]==null||p.les.includes(k))return;const v=7*Math.min(1,e/55)*Math.max(.25,1-(p.min-e)/45)*Math.max(.15,Math.min(1.5,1+(p.r0[i]-lv)/12)),w=PESO_PU[sl[i][0]];f+=v*w[0];c+=v*w[1];});
  return[Math.exp(.018*f),Math.exp(-.018*c)];
}
function pvPeso(p){
  if(S.mj)return PV_AC[p.act+1];
  const a=p.act,n=pvAnimo(p),e=p.re;let[f,c]=PESO_AC[a+1];const[x,y]=pvFresco(p);
  if(a>0){if(n<0||e==='cerrojo')c*=.88;else if(e==='contra')c*=1.1;if(n>0)f*=1.06;}
  if(a<0){if(e==='toque'||e==='presion')c*=.94;else if(e==='directo')c*=1.1;if(n<0)f*=.9;}
  if(n>0){f*=1.15;c*=1.25;}else if(n<0){f*=.86;c*=.78;}
  const r=p.rc||0; // sus cambios también los refrescan
  return[f*x*(1-.01*r),c*y*(1+.018*r)];
}
// el relato avisa cuando el rival cambia, así se puede contestar
function pvAvisa(p){
  if(S.mj)return;const n=pvAnimo(p);if(n===(p.an||0))return;p.an=n;if(!n||p.min>88)return;const Q=esc(nombre(p.r));
  pvDi(p,'tc',1,n>0?pvUno([`${Q} manda gente arriba y deja espacios atrás`,`${Q} se juega todo: más peligro, y más lugar para la contra`]):pvUno([`${Q} se metió atrás a cuidar el resultado`,`${Q} ya no ataca: cuesta más entrarle`]));
}
function pvOrden(p,v){
  if(p.act===v)return;p.act=v;const u=p.ev[p.ev.length-1],h=v>0?'Todos arriba. Más llegada, menos gente atrás':v<0?'A cuidarla. Llegan menos los dos':'El equipo vuelve a lo de siempre';
  if(u&&u[1]==='tc'&&!u[2]&&u[0]===pvM(p))u[3]=h;else pvDi(p,'tc',0,h);
}
