# la simulación no cambió: misma suerte, mismo resultado, contra la versión publicada (HEAD). python3 t_igual.py
import asyncio,subprocess,sys;sys.path.insert(0,'/home/claude/scripts')
from playwright.async_api import async_playwright
V={'antes':subprocess.run(['git','-C','/home/claude/master-futbol','show',(sys.argv[1] if len(sys.argv)>1 else 'HEAD')+':index.html'],capture_output=True,text=True).stdout,'ahora':open('/home/claude/master-futbol/index.html').read()}
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';D='/home/claude/pq/'
async def m():
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,h in V.items():
            for modo in('sim','club'):
                c=await b.new_context(viewport={'width':844,'height':390},service_workers='block');g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
                async def idx(r): await r.fulfill(body=h.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
                async def ruta(r):
                    try: await r.fulfill(body=open(D+r.request.url.split('/')[-1].split('?')[0],'rb').read(),headers={'access-control-allow-origin':'*'})
                    except FileNotFoundError: await r.abort()
                await g.add_init_script("(()=>{let a=777;Math.random=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};window.__sem=x=>{a=x}})()");await g.route('**/index.html',idx);await g.route(RAW+'**',ruta);await g.goto('http://localhost:8765/index.html');await g.wait_for_selector('.in-bt')
                await g.click('[data-act=paNueva]');await g.wait_for_timeout(200);await g.click(f'[data-act=nmModo][data-v={modo}]') if await g.query_selector(f'[data-act=nmModo][data-v={modo}]') else None;await g.wait_for_timeout(300)
                if modo=='sim': pass
                r=await g.evaluate("""c=>__t(c)""","""(()=>{__sem(12345);const bt=[...document.querySelectorAll('[data-act=nmModo]')].map(e=>e.dataset.v);nuevaTemporada();S.config.ritmo='todos';for(let i=0;i<70&&!S.se.fin;i++)jugarFecha(true);const s=JSON.stringify([S.se.ligas,S.se.copas]);window.__s=s;let h=0;for(let i=0;i<s.length;i++)h=h*31+s.charCodeAt(i)|0;return[bt,!!S.mc,S.se.fecha,s.length,h];})()""")
                R[k,modo]=r;print(k,modo,r,E[:2]);await c.close()
        await b.close()
    print('IGUAL' if all(R['antes',m]==R['ahora',m] or R['antes',m][2:]==R['ahora',m][2:] for m in('sim','club')) else 'DISTINTO')
asyncio.run(m())
