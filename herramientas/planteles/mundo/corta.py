import asyncio,sys,subprocess,time,json
from playwright.async_api import async_playwright
D='/home/claude/pq/';F=[json.load(open(D+f+'.json')) for f in('sudamerica','europa','norteamerica','asia','africa','mundo')]
real={**F[-1],'equipos':[{k:v for k,v in t.items() if k!='escudo'} for d in F for t in d['equipos']],'competiciones':[c for d in F for c in d['competiciones']],'clasicos':[],'paises':{k:v for d in F for k,v in d['paises'].items()}};real.pop('une');real.pop('campeones')
JS="""()=>{S.sinElegir=false;S.config.ritmo='todos';S.miPais='URU';usarMiPais();while(!S.se.fin)jugarFecha();const N=new Set(Object.values(S.teams).map(t=>t.n)),o={},v=(q)=>{for(const x of document.querySelectorAll('#vista *,#panel *')){if(x.children.length||!N.has(x.textContent)||!x.clientWidth)continue;let e=x;const cs=getComputedStyle(e);const c=e.scrollWidth-e.clientWidth;const k=q+' '+(e.className||e.tagName+' < '+(e.parentNode.className||e.parentNode.tagName));const r=o[k]=o[k]||{n:0,cor:{},min:999};r.n++;if(cs.overflow!=='visible'||cs.textOverflow==='ellipsis'){r.min=Math.min(r.min,e.clientWidth);if(c>1)r.cor[x.textContent]=c;}}};
 const ver=(q,f)=>{f();render();v(q);};for(const l of ligas())ver('ligas',()=>{ui.pais=l.p;ui.liga=l.id;ui.tab='ligas';});for(const c of copas())ver('copas',()=>{ui.tab='copas';ui.copa=c.id;});for(const p of ORDEN)ver('equipos',()=>{ui.tab='equipos';ui.eqPais=p;});for(const l of ligas())ver('temporada',()=>{ui.tab='temporada';ui.liga=l.id;});for(const l of ligas())ver('palmares',()=>{ui.tab='palmares';ui.palComp=l.id;ui.histLiga=l.id;});return o}"""
async def main():
  srv=subprocess.Popen(['python3','-m','http.server','8772','-d','/home/claude/mundo-inventado/juego'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
  try:
   async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':844,'height':390},service_workers='block');pg=await c.new_page()
    await pg.goto('http://localhost:8772/index.html');await pg.wait_for_function('()=>window.__t');await pg.wait_for_timeout(500)
    for n in['real']+sys.argv[1:]:
        pk=real if n=='real' else await pg.evaluate("s=>__t('mmArma('+s+')')",int(n));print(n,await pg.evaluate("pk=>__t('('+(pk=>aplicarPack(pk)).toString()+')')(pk)",pk));o=await pg.evaluate('q=>__t(q)()',JS)
        for k,r in o.items():
            if r['cor']: print('  ',k,'veces',r['n'],'ancho minimo',r['min'],'cortados',len(r['cor']),list(r['cor'].items())[:9])
    await b.close()
  finally: srv.kill()
asyncio.run(main())
