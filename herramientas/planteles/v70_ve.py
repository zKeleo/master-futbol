import asyncio,json,sys
from base import corre
T=[(844,390),(740,360),(1180,820)];T=[t for t in T if not sys.argv[1:] or str(t[0]) in sys.argv[1:]]
async def m(W,H):
    A=json.load(open('largo-mj.json'));B=json.load(open('largo-mc.json'));n=str(W)
    async def desb(pg):
        return await pg.evaluate("""()=>{const o=[],W=innerWidth,H=innerHeight;for(const e of document.querySelectorAll('#vista *,#top *,#tabs *')){const r=e.getBoundingClientRect();if(!r.width||!r.height||e.closest('svg'))continue;if((r.right>W+1||r.left<-1)&&!e.closest('.estadio'))o.push('fuera '+e.className+' '+e.textContent.slice(0,20)+' '+Math.round(r.right));if(e.children.length===0&&e.textContent&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow==='hidden')o.push('corta '+e.textContent.slice(0,40));}const v=document.querySelector('.hi-d,.hi-gr');if(v&&v.scrollHeight>v.clientHeight+1)o.push('alto '+v.className+' '+v.scrollHeight+'>'+v.clientHeight);if(document.documentElement.scrollHeight>H+1)o.push('pagina '+document.documentElement.scrollHeight);return o.slice(0,8);}""")
    async def foto(pg,ev,k,q,w=500):
        await ev(q);await pg.wait_for_timeout(w);await pg.screenshot(path=f'c-{k}-{n}.png');print(n,k,await desb(pg))
    async def mj(pg,ev):
        await foto(pg,ev,'mjvit',"()=>{ui.tab='mjVit';render()}");await foto(pg,ev,'mjcar',"()=>{ui.tab='mjCar';render()}")
        await foto(pg,ev,'mjadios',"()=>{mjRetiro();guardarYa();render()}",900)
        await foto(pg,ev,'mjhist',"()=>{hiAct('hiVer');}");await foto(pg,ev,'mjan',"()=>{hiAct('hiHs','an');}")
        L=await ev("async()=>{await hiCola;return JSON.stringify(await hiTr('readonly',c=>c.getAll()))}");open('fichas-mj.json','w').write(L)
    await corre('mj',mj,W,H,A['L'],2)
    async def mc(pg,ev):
        await foto(pg,ev,'mcvit',"()=>{S.mc.dt.n='Sergio Ledesma';ui.tab='mcClub';ui.ecV='vit';render()}");await foto(pg,ev,'mccar',"()=>{ui.tab='mcClub';ui.ecV='car';render()}")
        F=open('fichas-mj.json').read()
        await pg.evaluate("F=>window.__F=F",F);await ev("async()=>{const F=JSON.parse(__F);for(const f of F){f.g='';await hiTr('readwrite',c=>c.put(f));const g={...f,id:'hsim00001',mo:'sim',n:'Uruguay',c:0,est:'borrada',q:{tp:41,cp:9,mx:14},an:[],tr:[],t:5};await hiTr('readwrite',c=>c.put(g));for(let i=0;i<4;i++)await hiTr('readwrite',c=>c.put({...f,id:'hmas000'+i,n:['Bruno Etcheverry','Iván Arrospide','Washington Fernández Larrobla','Leo'][i],c:i+2,t:4-i,tr:f.tr.slice(0,1+i),est:i?'retiro':'borrada'}));}}")
        await foto(pg,ev,'lista',"()=>{ui.tab='inicio';ui.partidas=true;render();hiAct('hiAbre')}",1200)
        await foto(pg,ev,'lista2',"()=>{hiAct('hiSel',ui.hd.L.find(x=>x.est==='retiro').id)}");await foto(pg,ev,'sim',"()=>{hiAct('hiF','sim')}")
        await foto(pg,ev,'camp',"()=>{hiAct('hiVer');hiAct('hiHs','camp')}")
        await foto(pg,ev,'part',"()=>{ui.hd=null;ui.partidas=true;render()}");await foto(pg,ev,'perfil',"()=>{ui.partidas=false;ui.pf='perfil';render()}")
        await foto(pg,ev,'mcadios',"()=>{ui.pf=null;ui.tab='mcSem';hiRetiraDT();render()}",900)
        await foto(pg,ev,'mctras',"()=>{ui.hd=null;ui.tab='mcClub';ui.ecV='car';render()}")
    await corre('mc',mc,W,H,B['L'],2)
for t in T:asyncio.run(m(*t))
