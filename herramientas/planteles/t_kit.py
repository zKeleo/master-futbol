# Todos los estilos en todas las pantallas. bash probar.sh t_kit.py
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
JS=r"""(M)=>{const E=Object.keys(KIT_N),C={l:['f2f4f8','1f3f91'],r:['f2c200','1c1c1c'],g:['1f3f91','d0102e'],f:['ffffff','d0102e'],v:['ffffff','d0102e'],w:['0a1f5c','d0102e','ffffff'],a:['0f7a3d','ffffff'],o:['d0102e','1c1c1c'],h:['1f3f91','f2c200'],i:['ffffff','d0102e','1c1c1c'],x:['ffffff','d0102e'],z:['ffffff','1f3f91'],m:['d0102e','1c1c1c'],q:['ffffff','1f3f91'],c:['ffffff','d0102e'],y:['ffffff','1f3f91'],u:['6cb6e4','ffffff'],s:['d0102e','ffffff'],k:['ffffff','d0102e'],j:['ffffff','d0102e','1c1c1c'],t:['ffffff','7a1e3a','0f5a34'],d:['d0102e','ffffff'],n:['ffffff','d0102e','1f3f91']},T=Object.values(S.teams);
 window.__E=E;const K=E.map((e,i)=>{const t=T[i];KIT_T.set(t.p+t.n,[e,...C[e],...(C[e].length<3?['']:[]),'','','']);return t;});KIT_M.clear();const st='<svg style="width:100%;height:100%"';
 if(M==='a')return document.body.innerHTML='<div style="background:#1f6b45;display:grid;grid-template-columns:repeat(10,1fr);gap:4px;font:12px system-ui;color:#fff">'+K.map((t,i)=>`<div style="text-align:center">${camiseta(t.id,10,false,84)}<div style="height:200px;overflow:hidden">${mjFig(i%16,t.id,10,{vb:'0 60 270 270',fondo:false}).replace('<svg','<svg style="width:100%;height:100%"')}</div>${KIT_N[E[i]]}</div>`).join('')+'</div>',E.length;
 if(M==='b')return document.body.innerHTML='<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4px">'+K.slice(1).map((t,i)=>`<div style="height:172px">${figVest(t.id).replace('<svg','<svg style="width:100%;height:100%"')}</div>`).join('')+'</div>';
 if(M==='c')return document.body.innerHTML='<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:4px">'+K.map((t,i)=>`<div style="height:290px;overflow:hidden">${figDebut(i%3,t.id,10,'Pérez',7).replace('viewBox="0 0 1344 756"','viewBox="600 220 210 380"').replace('<svg','<svg style="width:100%;height:100%"')}</div>`).join('')+'</div>';
 if(M==='d'){document.body.innerHTML='<canvas id="zz" width="1500" height="1000" style="width:1500px"></canvas>';return K.map(t=>mjKit(t.id));}
}"""
exec(arma("""    await pg.set_viewport_size({'width':1400,'height':900})
    for m in 'ac': await ev("()=>{("+JS+")('"+m+"')}");await pg.wait_for_timeout(900);await pg.screenshot(path=f'/tmp/k_{m}.png')
""",'URU','sudamerica'))
