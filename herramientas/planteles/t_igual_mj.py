# Mi jugador comparte el motor con Mi club: con la misma suerte tiene que dar la misma carrera antes y ahora. python3 t_igual_mj.py [ANTES.html]
import sys,asyncio,subprocess;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
G='/home/claude/master-futbol';A=open(sys.argv[1]).read() if len(sys.argv)>1 else subprocess.run(['git','-C',G,'show','HEAD:index.html'],capture_output=True,text=True).stdout
JS="""(()=>{__sem(4242);Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();mjArranca(S.mjN.of[2]||S.mjN.of[0]);S.gid='x';S.config.ritmo='todos';const o=[];for(let y=0;y<3;y++){while(!S.se.fin){if(S.mj.le)mjCura();jugarFecha(true);}o.push(S.mj.an.pj,Math.round(S.mj.tec),mjJ()[5]);S.mj.of=[];nuevaTemporada();}const s=JSON.stringify([S.se,S.mc,S.mj,S.jug[S.mc.club],S.hist]);let h=0;for(let i=0;i<s.length;i++)h=h*31+s.charCodeAt(i)|0;return[o,s.length,h];})()"""
async def m():
    R=[]
    async with async_playwright() as p:
        for html in(A,open(G+'/index.html').read()):
            b,pg,err=await B.abre(p,844,390)
            H=html
            async def idx(r): await r.fulfill(body=H.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
            await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.add_init_script("(()=>{let a=777;Math.random=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};window.__sem=x=>{a=x}})()");await pg.reload();await pg.wait_for_selector('.in-bt')
            await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=mj]');await pg.wait_for_selector('.bv-pk[data-v=sudamerica]');await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.mj-cr',timeout=60000)
            R.append(await pg.evaluate('c=>__t(c)',JS));print(R[-1],err[:2]);await b.close()
    print('IGUAL' if R[0]==R[1] else 'DISTINTO')
asyncio.run(m())
