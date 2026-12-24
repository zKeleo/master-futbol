/* --- el equipo aprende tu idea ---
   Solo Mi club. S.mc.ap = {idea: 0 a 100}, cuánto la conoce el equipo. Se aprende jugando con ella y se olvida de a poco si no la usás. Con 82 rinde lo normal:
   por debajo les cuesta, por arriba la juegan de memoria. Cambiarla en el entretiempo usa lo que saben de la otra */
const AP_0=35,AP_1=66;
function apDe(e){const m=S.mc;if(!m.ap)m.ap={[mcEs()]:AP_1};return m.ap[e]==null?AP_0:m.ap[e];}
const apTx=a=>a<50?'Recién la conocen':a<70?'La van entendiendo':a<88?'La conocen bien':'La juegan de memoria';
const apEf=a=>{const w=Math.max(-1,(a-82)/25);return[Math.exp(.065*w),Math.exp(-.055*w)];};
function apJuega(p){ // al terminar el partido
  if(S.mj||!S.mc||p.apd)return;p.apd=1;const e=mcEs(),x=p.es&&p.es!==e?p.es:null,m=S.mc;apDe(e);
  for(const k of Object.keys(IDEAS)){const a=apDe(k),u=k===e?(x?.5:1):k===x?.5:0;if(u)m.ap[k]=+Math.min(100,a+3.4*u*(1-a/106)).toFixed(1);else if(m.ap[k]>AP_0)m.ap[k]=+Math.max(AP_0,a-.5).toFixed(1);}
}
const apBar=k=>{const a=Math.round(apDe(k));return`<i class="ap" title="${apTx(a)}"><u style="width:${a}%"></u></i>`;};
