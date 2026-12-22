# mide en la canchita, para muchos clubes y las cinco formaciones, si algo se sale o se toca con otra cosa
import sys,json;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    JS='''(W)=>__t(`(()=>{const out={n:0,fuera:0,toca:0,ej:[]},cl=S.mc.club,f0=S.mc.f;
      const T=Object.values(S.teams).filter(t=>S.jug[t.id]&&S.jug[t.id].length>=16&&(t.p==='URU'||t.lv>66));
      for(const t of T){S.mc.club=t.id;S.mc.en={};S.mc.les={};for(const f in FORMAS){S.mc.f=f;S.mc.on=[];mcMejores();ui.tab='mcEq';ui.estT='once';ui.mcSel=null;S.mc.en={};S.mc.on.forEach((k,i)=>{if(i%3===1)S.mc.en[k]=60;});document.querySelector('#vista').innerHTML=vMcEst();
        const c=document.querySelector('.cancha').getBoundingClientRect(),J=[...document.querySelectorAll('.ju')].map((b,i)=>[...b.querySelectorAll('.cam,.jn,.jv')].map(e=>{const r=e.getBoundingClientRect(),m=e.classList.contains('cam')?[4,3]:[0,1];return{i,t:e.textContent,x:r.left+m[0],y:r.top+m[1],X:r.right-m[0],Y:r.bottom-m[1]};}));
        for(const a of J.flat()){out.n++;if(a.x<c.left+3||a.X>c.right-3||a.y<c.top+1||a.Y>c.bottom-1){out.fuera++;if(out.ej.length<14)out.ej.push(['fuera',t.n,f,a.t]);}}
        for(let p=0;p<J.length;p++)for(let q=p+1;q<J.length;q++)for(const a of J[p])for(const b of J[q])if(a.x<b.X&&b.x<a.X&&a.y<b.Y&&b.y<a.Y){out.toca++;if(out.ej.length<14)out.ej.push(['toca',t.n,f,a.t,b.t,Math.round(Math.min(a.X-b.x,b.X-a.x)),Math.round(Math.min(a.Y-b.y,b.Y-a.y))]);}}}
      S.mc.club=cl;S.mc.f=f0;out.clubes=T.length;return JSON.stringify(out)})()`)'''
    for w,h in[(844,390),(740,340),(932,430),(667,331),(1180,820)]:
        await pg.set_viewport_size({'width':w,'height':h});r=json.loads(await pg.evaluate(JS,w));print(w,h,'clubes',r['clubes'],'piezas',r['n'],'fuera',r['fuera'],'se tocan',r['toca'],r['ej'][:7])
    await pg.set_viewport_size({'width':844,'height':390})
    for n,(c,f) in enumerate([('Montevideo City Torque','4-3-3'),('Montevideo City Torque','5-3-2'),('Montevideo City Torque','3-5-2'),('Peñarol','4-4-2'),('Flamengo','4-2-3-1'),('Boca Juniors','4-3-3')]):
        await pg.evaluate("a=>__t(`(()=>{const t=Object.values(S.teams).filter(t=>t.n==='${a[0]}').sort((x,y)=>y.lv-x.lv)[0];S.mc.club=t.id;S.mc.f='${a[1]}';S.mc.on=[];S.mc.en={};S.mc.les={};mcMejores();S.mc.en[S.mc.on[2]]=60;ui.tab='mcEq';ui.mcSel=null;render()})()`)",[c,f]);await pg.wait_for_timeout(250);await pg.screenshot(path=f'/home/claude/ref/v-p{n}.png',clip={'x':15,'y':160,'width':520,'height':230})
""",'URU','sudamerica'))
