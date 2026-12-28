import asyncio,json
from base import corre
async def a(pg,ev):
    X='"><img src=x onerror=window.__pw=1>'
    for n,b in {'basura':'<html>','nulo':'{"trofeos":null}','lista':'{"trofeos":[1]}','sucio':json.dumps({'trofeos':{'libertadores':[X,X],'uru1':['a','data:image/svg+xml;base64,PHN2Zz4='],'arg1':['a','data:image/webp;base64,AAAA'],'__proto__':['a','b'],'bra1':[1,{}],'sudamericana':['a','javascript:1']}})}.items():
        r=(lambda b:(lambda rt:asyncio.ensure_future(rt.fulfill(body=b,headers={'access-control-allow-origin':'*'}))))(b)
        await pg.route('**/trofeos.json',r)
        print(n,await ev("async()=>{delete S.trV;for(const c of S.comps)delete c.trofeo;await trOficial();ui.tab='mcClub';ui.ecV='vit';render();return[S.comps.filter(c=>c.trofeo).length,window.__pw||0,S.trV||0]}"));await pg.unroute('**/trofeos.json')
async def viejo(pg,ev):
    import subprocess
    v=subprocess.run(['git','-C','/home/claude/master-futbol-paquetes','show','HEAD:trofeos.json'],capture_output=True,text=True).stdout
    await pg.unroute('**/trofeos.json');await pg.wait_for_timeout(3000);await pg.evaluate('v=>window.__v=v',v)
    print('pasa de fotos a dibujos',await ev("async()=>{const V=JSON.parse(__v).trofeos;let n=0;for(const c of S.comps){if(V[c.id]){ESC['r~'+c.id]=V[c.id][1];c.trofeo='db';n++;}else delete c.trofeo;}const propio=S.comps.find(c=>c.id==='uru1');ESC['r~uru1']=V.bra1[1];S.trV=1;await trOficial();const N=JSON.parse(await(await fetch(PAQUETES+'trofeos.json')).text()).trofeos;return[n,S.trV,S.comps.filter(c=>c.trofeo==='db').length,S.comps.length,S.comps.filter(c=>N[c.id]&&ESC['r~'+c.id]!==N[c.id][1]).map(c=>c.id)]}"))
asyncio.run(corre('mc',viejo,partida=json.load(open('largo-mc.json'))['L']))
asyncio.run(corre('mc',a,partida=json.load(open('largo-mc.json'))['L']))
