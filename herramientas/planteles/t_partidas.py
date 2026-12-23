# Dos partidas con paquetes distintos: borrar una no le toca los escudos a la otra. python3 t_partidas.py
import sys,asyncio;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import abre,D
from playwright.async_api import async_playwright
EST="()=>({gid:S.gid,pack:S.pack.nombre,cargados:Object.keys(ESC).length,tarjetas:PT.l.map(x=>[x.id,x.pack,(x.top||[]).map(t=>t.e?1:0).join('')]),enPantalla:[...document.querySelectorAll('.pa-c')].map(c=>c.querySelectorAll('.pa-esc img').length+' escudos, '+c.querySelectorAll('.pa-esc .dot').length+' sin')})"
CUENTA="async()=>{const r={};for(const g of['p1','p2','p3'])r[g]=await dbHacer('e','readonly',s=>s.count(rangoEsc(g)));return r}"
async def nueva(pg,pq):
    await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector(f'.bv-pk[data-v={pq}]');await pg.click(f'.bv-pk[data-v={pq}]');await pg.click('[data-act=bvBajar]')
    await pg.wait_for_timeout(5000)
async def m():
    async with async_playwright() as p:
        for orden in ('abierta','otra'):
            b,pg,err=await abre(p,844,390);ev=lambda q:pg.evaluate('q=>__t(q)()',q)
            await nueva(pg,'sudamerica');await ev("()=>{if(!S.miPais){S.miPais='URU';usarMiPais()}ui.elige=null;guardarYa();ui.tab='inicio';render()}");await pg.wait_for_timeout(400)
            await ev("()=>{ui.partidas=true;render()}");await nueva(pg,'europa');await ev("()=>{if(!S.miPais){S.miPais='ENG';usarMiPais()}ui.elige=null;guardarYa();ui.tab='inicio';ui.partidas=true;render()}");await pg.wait_for_timeout(500)
            print(orden,'antes',await ev(EST),await ev(CUENTA));act=await ev("()=>S.gid");otra='p1' if act!='p1' else 'p2'
            v=act if orden=='abierta' else otra;await pg.click(f'[data-act=paBorrar][data-v={v}]');await pg.wait_for_timeout(1500);print('  borré',v,await ev(EST),await ev(CUENTA));await pg.screenshot(path=f'/home/claude/ref/part-{orden}.png')
            await pg.reload();await pg.wait_for_selector('.in-bt');await pg.wait_for_timeout(1200);print('  reabrir',await ev(EST),'inicio con escudo',await ev("()=>!!document.querySelector('.ib-k img')||S.mc==null"));print('  errores',err);await b.close()
# una tarjeta que ya había quedado sin escudos (el error viejo) se cura sola al abrir el juego
async def cura():
    async with async_playwright() as p:
        b,pg,err=await abre(p,844,390);ev=lambda q:pg.evaluate('q=>__t(q)()',q)
        await nueva(pg,'sudamerica');await ev("()=>{if(!S.miPais){S.miPais='URU';usarMiPais()}ui.elige=null;guardarYa();ui.tab='inicio';ui.partidas=true;render()}")
        await nueva(pg,'europa');await ev("()=>{if(!S.miPais){S.miPais='ENG';usarMiPais()}ui.elige=null;guardarYa();}");await pg.wait_for_timeout(500)
        await ev("()=>{const L=JSON.parse(localStorage.getItem(PT_CLAVE));for(const x of L.l)for(const t of x.top){t.e=null;delete t.i}localStorage.setItem(PT_CLAVE,JSON.stringify(L));guardarYa=()=>{};ptAnotar=()=>{}}")
        await pg.reload();await pg.wait_for_selector('.in-bt');await pg.wait_for_timeout(2500);print('tarjetas rotas, al reabrir',await ev(EST),err);await b.close()
asyncio.run(m());asyncio.run(cura())
