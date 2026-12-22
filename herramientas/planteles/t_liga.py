import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();ui.rev=null;ui.tab='ligas';ui.liga=mcLiga().id;ui.pais='URU';render()}")
    for w,h in [(640,300),(667,331),(700,320),(740,340),(780,360),(800,340),(844,390),(915,412),(932,430),(1180,820),]:
        await pg.set_viewport_size({'width':w,'height':h});await pg.wait_for_timeout(250);await ev("()=>document.querySelector('.fecha-col').scrollIntoView()");await foto(f'l{w}')
        print(w,h,await ev('''()=>{const o=[];const tb=document.querySelector('#vista table');let x=tb,p=[];while(x&&x.id!=='vista'){if(x.scrollWidth>x.clientWidth+1)p.push(x.className+' '+(x.scrollWidth-x.clientWidth));x=x.parentElement;}
          const f=[...document.querySelectorAll('.fecha-col *')].filter(e=>e.children.length===0&&e.textContent.trim()).map(e=>{const r=e.getBoundingClientRect(),c=document.querySelector('.fecha-col').getBoundingClientRect();return[e.textContent.trim().slice(0,24),Math.round(r.left-c.left)]}).filter(x=>x[1]<4);
          const s=[...document.querySelectorAll('.fecha-col *')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth).map(e=>e.className+':'+e.textContent.trim().slice(0,16)).slice(0,4);
          return JSON.stringify([p,f.slice(0,5),s,document.documentElement.scrollWidth-innerWidth])}'''))
    for w,h in [(667,331),(740,340)]:
        await pg.set_viewport_size({'width':w,'height':h})
        print(w,await ev('''()=>{const o=[];const mira=n=>{render();for(const e of document.querySelectorAll('#vista *')){const c=getComputedStyle(e);if(e.scrollWidth>e.clientWidth+1&&/auto|scroll/.test(c.overflowX)&&!/chips|et-camino|mc-clubes/.test(e.className)){const p=e.previousElementSibling;o.push(n+': '+e.className+' +'+(e.scrollWidth-e.clientWidth)+' '+(p?p.textContent.slice(0,24):''));}}};
          for(const l of ligas()){ui.tab='ligas';ui.pais=l.p;ui.liga=l.id;mira('liga '+l.name+' '+l.p);}
          for(const id in S.se.copas){ui.tab='copas';ui.copa=id;mira('copa '+S.se.copas[id].def.name);}
          for(const t of ['temporada','palmares','equipos','armado']){ui.tab=t;mira(t);}
          return [...new Set(o)].slice(0,40)}'''))
""",'URU','sudamerica'))
