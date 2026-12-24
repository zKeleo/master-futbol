# Cuánto rinde la cantera: juveniles que llegan, y tres maneras de criar al mismo pibe. python3 t_can3.py [HEAD|ahora]
import sys,subprocess,asyncio;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
CASOS="[['grande',3,'interior'],['chico',1,'barrio'],['chico',3,'interior'],['chico',5,'continente']]"
async def m(cual):
    html=open('/home/claude/master-futbol/index.html').read() if cual=='ahora' else subprocess.run(['git','-C','/home/claude/master-futbol','show',cual+':index.html'],capture_output=True,text=True).stdout
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,844,390)
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt');ev=lambda q:pg.evaluate('q=>__t(q)()',q)
        await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=mj]');await pg.wait_for_selector('.bv-pk[data-v=sudamerica]');await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.mj-cr',timeout=60000)
        await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);S.jug[S.mc.club]=S.jug[S.mc.club].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.hasta=2099;window.__s0=partidaTxt();}")
        print(cual,'| llegan a nivel de titular a los 19 criándolos solo en la reserva / con techo para ser titular / techo 85 o más')
        for c in await ev("""()=>{const R=[];for(const [club,niv,z] of %s){const l=ligas().find(l=>l.id==='uru1'),T=l.teams.slice().sort((a,b)=>S.teams[b].lv-S.teams[a].lv),t=club==='grande'?T[0]:T[T.length-3];S.mc.club=t;S.mc.eco=null;S.mc.oj={z,p:'T'};S.mc.can=[];S.mc.sal=[];ec().ins.can=niv;const lv=S.teams[t].lv,N=[];
          for(let i=0;i<1500;i++){const c=canNace(),e=edadJ(c.j),te=c.j[6];c.fir=true;S.mc.can=[c];const n=(19-e)*38,T0=S.se.total;S.se.total=38;const pl=typeof canPlantel==='function'?canPlantel:null;const L=S.jug[t];S.jug[t]=[];for(let f=0;f<n;f++)canFecha();S.jug[t]=L;S.se.total=T0;N.push([c.j[5],te]);}
          const p=f=>Math.round(N.filter(f).length/N.length*100);R.push([club,'cantera '+niv,z,'nivel del club '+lv,p(q=>q[0]>=lv-1),p(q=>q[1]>=lv-1),p(q=>q[1]>=85)]);}return R}"""%CASOS): print('  ',c)
        # el mismo pibe de 17, nivel 60 y techo 80, en un club de nivel 68: tres años
        print('  el mismo pibe (17 años, 60 de nivel, techo 80), nivel a los 20:')
        for nom,mi in (('titular',90),('un rato por partido (25 min)',25),('en el plantel sin jugar',0),('en la reserva',-1)):
            print('    ',nom,await ev("""()=>{const mi=%d,o=[];for(let r=0;r<12;r++){S=normalizar(JSON.parse(window.__s0));PLANT.clear();const l=ligas().find(l=>l.id==='uru1');S.mc.club=l.teams.slice().sort((a,b)=>Math.abs(S.teams[a].lv-68)-Math.abs(S.teams[b].lv-68))[0];S.mc.can=[];S.mc.sal=[];S.mc.oj={z:'barrio',p:'T'};
              const j=['Pibe Prueba',77,'M','URU',S.year-17,60,80,0,0,null];let c=null;if(mi<0){c={j,h:[58,59,60],plan:'reserva',de:'',pj:0,g:0,fir:true,x:0,y:S.year};S.mc.can=[c];}else S.jug[S.mc.club].push(j);
              for(let y=0;y<3;y++){const n=38,T0=S.se.total;S.se.total=n;for(let f=0;f<n;f++){if(mi>0&&typeof canJugo==='function')canJugo(j,mi,6.6);canFecha();}S.se.total=T0;S.year++;
                if(mi>=0){if(typeof canJugo!=='function'||edadJ(j)>24){const e=edadJ(j),pj=mi?n:0,b=pj>=20?1.25:.6;j[5]+=Math.min(j[6]-j[5],Math.round((e<=20?1.7:1.2)*b*(j[6]-j[5]>14?2:1)*Math.random()*1.6));}}}
              o.push(j[5]);}return Math.round(o.reduce((a,b)=>a+b,0)/o.length*10)/10}"""%mi))
        print('  errores',err);await b.close()
for c in sys.argv[1:] or ['HEAD','ahora']: asyncio.run(m(c))
