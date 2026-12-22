# entra a Mi club con un paquete y deja las ayudas para probar retos (vuelve, pone, prueba)
import asyncio
from playwright.async_api import async_playwright
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';D='/home/claude/pq/';MF='/home/claude/master-futbol/index.html';IMG='/home/claude/img/rt-'
F="""()=>{window.R0=JSON.stringify(S);window.N0=JSON.stringify(ui.mcn);
window.vuelve=()=>{S=normalizar(JSON.parse(R0));CLAS_DE=null;PLANT.clear();S.config.ritmo='todos';ui.mcn=JSON.parse(N0);ui.tab='inicio';};
window.pone=v=>{for(const j of S.jug[S.mc.club]){j[5]=v;j[6]=Math.max(v,j[6]);}PLANT.clear();S.jugN=(S.jugN||0)+1;S.teams[S.mc.club].lv=nivelJ(S.mc.club);mcMejores();};
window.prueba=(k,niv,pais,anios=14)=>{vuelve();const c=rtPueden(k).filter(x=>!pais||x[1].p===pais);if(!c.length)return k+' sin clubes';const x=c[Math.floor(c.length*.6)];ui.mcn.rt=k;ui.mcn.dt.n='X';if(!rtEmpezar(k,x[0]))return'no empezó';
 const o=[k,niv,nombre(S.mc.club),'plata '+ecP(S.mc.plata),'fecha '+S.se.fecha+'/'+S.se.total,rtFila()[0].replace(/<svg.*?<\\/svg>/,'').replace(/<[^>]+>/g,' ').trim()];
 if(k==='ocho'){const d=ordenDescenso(S.mc.rt.l);o.push('puesto '+(d.indexOf(S.mc.club)+1)+'/'+d.length);}
 for(let y=0;y<anios&&!S.mc.rt.fin;y++){pone(niv);while(!S.se.fin&&!S.mc.rt.fin){jugarFecha();if(S.se.fecha%10===0){mcMejores();render();}}
  if(S.mc.rt.fin)break;if(k==='pai'&&S.mc.ofs.length&&S.mc.rt.ps.includes(S.teams[S.mc.club].p)){const q=S.mc.ofs[0].t;ui.mcn=null;mcFirmar(q);nuevaTemporada();o.push('va a '+nombre(q));continue;}
  if(S.mc.fuera&&k==='pai'){S.mc.fuera=false;}if(k==='fun'&&niv>50)0;nuevaTemporada();}
 ui.tab='mcSem';render();const r=S.mc.rt;o.push('FIN '+r.fin,r.por,'año '+(S.year-r.y0+1),'cartel '+!!document.querySelector('.rt-fin'),'desc '+(r.des||'-'));return o.join(' | ');};return 1}"""

def corre(cuerpo,pq='sudamerica',w=844,h=390):
  async def main():
    async with async_playwright() as p:
      b=await p.chromium.launch();c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,service_workers='block');pg=await c.new_page();err=[]
      pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
      async def idx(r): await r.fulfill(body=open(MF).read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
      await pg.route('**/index.html',idx)
      async def ruta(r): await r.fulfill(body=open(D+r.request.url.split('/')[-1].split('?')[0],'rb').read(),headers={'access-control-allow-origin':'*'})
      await pg.route(RAW+'**',ruta);ev=lambda q:pg.evaluate('q=>__t(q)()',q)
      async def foto(n): await pg.wait_for_timeout(300);await pg.screenshot(path=IMG+n+'.png')
      await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(400);await pg.evaluate("document.getElementById('carga')&&document.getElementById('carga').remove()")
      if await pg.query_selector('.in-bt [data-act=paNueva]'): await pg.click('[data-act=paNueva]');await pg.click('[data-act=nmModo][data-v=sim]') # primera vez
      x=f'.bv-pk[data-v={pq}]'
      await pg.click(x);await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.elige',timeout=30000);await pg.click('.pais');await pg.click('[data-act=miPais]')
      await pg.evaluate("document.querySelector('[data-act=paNueva]')||document.querySelector('.in-bt [data-act=partidas]').click()");await pg.click('[data-act=paNueva]');await pg.click('[data-act=nmModo][data-v=mc]');await pg.wait_for_selector(x);await pg.click(x);await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.mc-dt',timeout=30000)
      await pg.fill('.mc-form input','Bruno Olivera');await pg.click('[data-act=mcAClub]');await pg.click('[data-act=mcVerClubes]')
      await cuerpo(pg,ev,foto);print('errores',err);await b.close()
  asyncio.run(main())
