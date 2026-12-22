import asyncio,json,collections,re
from playwright.async_api import async_playwright
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';D='/home/claude/master-futbol-paquetes/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    c=await b.new_context(viewport={'width':844,'height':390},device_scale_factor=1.5,service_workers='block');pg=await c.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
    async def idx(r): await r.fulfill(body=open('/home/claude/master-futbol/index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
    await pg.route('**/index.html',idx)
    async def ruta(r): await r.fulfill(body=open(D+r.request.url.split('/')[-1].split('?')[0],'rb').read(),headers={'access-control-allow-origin':'*'})
    await pg.route(RAW+'**',ruta);ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    async def foto(n): await pg.wait_for_timeout(250);await pg.screenshot(path=f'/home/claude/img/v17-{n}.png')
    async def nueva(m):
        # partida nueva desde el inicio: a mis partidas si ya hay alguna, y el modo
        await ev("()=>{ui.tab='inicio';render()}")
        if await pg.query_selector('.in-bt [data-act=partidas]'): await pg.click('[data-act=partidas]')
        await pg.click('[data-act=paNueva]');await pg.click(f'[data-act=nmModo][data-v={m}]')
    await pg.goto('http://localhost:8765/index.html');await pg.wait_for_selector('.in-bt');await nueva('sim');await pg.click('.bv-pk[data-v=mundo]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.elige',timeout=30000)
    await pg.click('.pais[data-v=URU]');await pg.click('[data-act=miPais]')
    R=await ev("""()=>{S.config.ritmo='todos';const o=[],t0=JSON.stringify(S).length;while(!S.se.fin){jugarFecha();for(const l of ligas())o.push([l.id,S.se.fecha,portalFecha(l.id)]);}const z=[];for(const l of ligas())z.push([l.id,portalTemporada(l.id)]);guardarYa();render();return{o,z}}""")
    json.dump(R,open('/home/claude/img/portales.json','w'),ensure_ascii=False)
    al=json.dumps(R,ensure_ascii=False);print('malos',re.findall(r'.{40}(?:undefined|NaN|\[object|null [a-z]).{20}',al)[:5])
    porf=collections.defaultdict(list)
    for l,f,it in R['o']:
      for x in it:
        if x['tipo']=='gente': porf[f].append(x['texto'])
    print('fecha: comentarios / distintos',[(f,len(v),len(set(v))) for f,v in list(porf.items())[::9]])
    seg=0;tot=0;ult={}
    for l,f,it in R['o']:
      g={x['texto'] for x in it if x['tipo']=='gente'}
      if g: tot+=1;seg+=bool(g&ult.get(l,set()));ult[l]=g
    print('misma liga repite de una fecha a la otra',seg,'de',tot)
    sin=sum(1 for l,f,it in R['o'] if it and not any(x['tipo']=='gente' for x in it));print('portales sin gente',sin,'de',sum(1 for x in R['o'] if x[2]))
    ca=[x['texto'] for l,it in R['z'] for x in it if x['tipo']=='gente'];print('cierre',len(ca),len(set(ca)))
    ti=collections.Counter(x['tipo']+':'+re.sub(r'[A-ZÁÉÍÓÚÑ][\w\.\'áéíóúñ-]*( [A-ZÁÉÍÓÚÑ][\w\.\'áéíóúñ-]*)*|\d+','#',x['titulo']) for l,f,it in R['o'] for x in it);print(ti.most_common(60))
    # barra del cierre
    await ev("()=>{ui.tab='temporada';render()}");s0=await pg.evaluate("(()=>{const l=document.querySelector('#vista .selector .chips.linea');l.scrollLeft=l.scrollWidth*.7;return[l.scrollLeft,l.scrollWidth]})()")
    v=await pg.evaluate("(()=>{const l=document.querySelector('#vista .selector .chips.linea'),r=l.getBoundingClientRect();const b=[...l.children].find(b=>b.getBoundingClientRect().left>r.left+200);b.click();return b.textContent})()")
    print('barra',s0,v,await pg.evaluate("(()=>{const l=document.querySelector('#vista .selector .chips.linea');return[l.scrollLeft,l.querySelector('[aria-pressed=true]').textContent]})()"));await foto('cierre')
    await ev("()=>{ui.tab='copas';ui.copa='libertadores';render()}");await foto('copas1');await pg.click('[data-act=cajaCopa]');await foto('copas2')
    await pg.click('.desp .conts button:nth-child(2)');await pg.click('.desp-paises .chip:nth-child(4)');await foto('copas3');await pg.click('.desp-comps button');await foto('copas4');await pg.click('[data-act=cajaCopa]');await foto('copas5')
    print('errores',err);await b.close()
asyncio.run(main())
