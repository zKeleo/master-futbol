import asyncio,json
from base import corre
async def a(pg,ev):
    X='"><img src=x onerror=window.__pw=1>'
    for n,b in {'basura':'<html>','nulo':'{"trofeos":null}','lista':'{"trofeos":[1]}','sucio':json.dumps({'trofeos':{'libertadores':[X,X],'uru1':['a','data:image/svg+xml;base64,PHN2Zz4='],'arg1':['a','data:image/webp;base64,AAAA'],'__proto__':['a','b'],'bra1':[1,{}],'sudamericana':['a','javascript:1']}})}.items():
        r=(lambda b:(lambda rt:asyncio.ensure_future(rt.fulfill(body=b,headers={'access-control-allow-origin':'*'}))))(b)
        await pg.route('**/trofeos.json',r)
        print(n,await ev("async()=>{delete S.trV;for(const c of S.comps)delete c.trofeo;await trOficial();ui.tab='mcClub';ui.ecV='vit';render();return[S.comps.filter(c=>c.trofeo).length,window.__pw||0,S.trV||0]}"));await pg.unroute('**/trofeos.json')
asyncio.run(corre('mc',a,partida=json.load(open('largo-mc.json'))['L']))
