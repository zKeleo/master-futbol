# las escenas dibujadas con cada futbolista, y los ocho técnicos, con los colores de distintos clubes -> ref/escenas.png
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.set_viewport_size({'width':1500,'height':1210})
    print(await ev('''()=>{const t=['Peñarol','Nacional','Danubio','Defensor Sporting','Boston River','Montevideo City Torque'].map(n=>Object.values(S.teams).find(t=>t.n===n)).filter(Boolean).map(t=>t.id),d=document.createElement('div');d.style.cssText='position:fixed;inset:0;z-index:999999;background:#0E1A36;display:grid;grid-template-columns:repeat(24,1fr);gap:6px;align-content:start';
      const c=(h,s,a)=>`<div style="grid-column:span ${s};height:${a}px;overflow:hidden">${h}</div>`;d.innerHTML=[0,2,3].map((x,i)=>c(figPrensa(t[i],x),8,280)).join('')+[2,3,8].map((x,i)=>c(figPrensa(t[i+3],x),8,280)).join('')+[0,1,2].map((x,i)=>c(figOficina(t[(i+1)%t.length],x),8,280)).join('')+[0,1,2,3,4,5,6,7].map(i=>{const[a,b]=colores(S.teams[t[i%t.length]]);return c(dtSvg(i,a,b),3,330)}).join('');document.body.append(d);return t.length}'''))
    await pg.wait_for_timeout(1500);await pg.screenshot(path='/home/claude/ref/escenas.png');print('faltan',await ev("()=>[...document.querySelectorAll('image')].map(i=>i.getAttribute('href')).filter(h=>!h).length"))
""",'URU','sudamerica'))
