# el cartel de la competición nunca queda debajo del marcador ni cortado, con todas las copas y en todos los tamaños (también iPhone con la cámara)
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
PQ=sys.argv[1] if len(sys.argv)>1 else 'sudamerica'
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]');await pg.click('[data-act=jugar]')
    for pant in('previa','en vivo'):
     if pant=='en vivo':await pg.click('[data-act=pvIr]');await pg.click('[data-act=pvPau]')
     print(pant)
     for W,H,m in [(852,393,59),(844,390,47),(740,360,0),(667,375,0),(932,430,59),(1180,820,0)]:
         await pg.set_viewport_size({'width':W,'height':H});await ev("()=>{for(const k of['--sal','--sar'])document.documentElement.style.setProperty(k,'"+str(m)+"px')}")
         r=await ev("()=>{const p=pvA(),c0=p.c,mal=[],vis=new Set();for(const k of copas()){p.c=k.id;render();const z=document.querySelector('.pz'),b=z.querySelector('b'),M=document.querySelector('.pt-m').getBoundingClientRect(),r=z.getBoundingClientRect(),t=b.textContent;if(vis.has(t))continue;vis.add(t);if(r.right>M.left-8)mal.push('TAPADO '+t+' '+Math.round(r.right-M.left));if(b.scrollWidth>b.clientWidth+1||b.scrollHeight>b.clientHeight+3)mal.push('cortado '+t);if(r.height>50&&innerWidth<1000)mal.push('alto '+t+' '+r.height);}p.c=c0;p.f=58;render();const r=document.querySelector('.pz').getBoundingClientRect(),M=document.querySelector('.pt-m').getBoundingClientRect();if(r.right>M.left-8)mal.push('TAPADO fecha');return[vis.size,mal]}")
         print(W,H,r)
     if pant=='previa':
        await pg.set_viewport_size({'width':852,'height':393});await ev("()=>{for(const k of['--sal','--sar'])document.documentElement.style.setProperty(k,'59px');const p=pvA();p.c0=p.c;p.c=(copas().find(k=>nomComp(k.id).includes('AUF'))||copas()[0]).id;render()}");await pg.screenshot(path='/home/claude/ref/cartel-pre.png');await ev("()=>{pvA().c=pvA().c0;render()}")
    await pg.set_viewport_size({'width':852,'height':393});await ev("()=>{for(const k of['--sal','--sar'])document.documentElement.style.setProperty(k,'59px')}")
    for n,q in(('a','Sudamericana'),('b','Supercopa')):
        await ev("()=>{const k=copas().find(k=>nomComp(k.id).includes('"+q+"'));if(k)pvA().c=k.id;render()}");await pg.screenshot(path=f'/home/claude/ref/cartel-{n}.png')
corre(c,844,390,PQ)
