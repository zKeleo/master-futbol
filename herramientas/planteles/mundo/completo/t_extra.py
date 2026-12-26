from base import *
from t_sacar import servir,todo,H,VE,PAN
AR=AQ+'mundo-completo.json'
def lee(h):
    def rep(a,b):
        nonlocal h
        assert h.count(a)==1,(h.count(a),a[:80]);h=h.replace(a,b)
    rep("  if(!pk.sinPlanteles)armarPlanteles(st);","  const X=pk.extra||{};for(const id in X.camisetas||{})if(st.teams[id])st.teams[id].kit=X.camisetas[id];for(const id in X.colores_conocidos||{}){const t=st.teams[id];if(t&&!t.c1)[t.c1,t.c2]=X.colores_conocidos[id];}if(X.promedios_previos)st.prev=X.promedios_previos;\n  if(!pk.sinPlanteles)armarPlanteles(st);")
    rep("f=!t.sel&&KIT_T.get(t.p+t.n)","f=!t.sel&&(t.kit||KIT_T.get(t.p+t.n))");rep("k=[t.p,t.n,a,b,t.ck||0,t.sel||0].join()","k=[t.p,t.n,a,b,t.ck||0,t.sel||0,t.kit||0].join()")
    rep("const v=PREVIAS[id]&&/Sudam|Mundo/.test(S.pack.nombre)&&PREVIAS[id];","const v=S.prev?S.prev[id]:PREVIAS[id]&&/Sudam|Mundo/.test(S.pack.nombre)&&PREVIAS[id];")
    return h
FOTO='''()=>{const T=Object.values(S.teams);return JSON.stringify({k:T.map(t=>[t.id,kitT(t)]),c:T.map(t=>[t.id,colores(t).join()]),p:['uru1','arg1','par1','col1'].map(l=>promedios(l))})}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();R={}
    for n,h in(('hoy',H),('recortado',todo(H)),('recortado que lee extra',lee(todo(H)))):
        pg=await pagina(b,red=False);await pg.unroute('**/index.html');await pg.route('**/index.html',servir(h));await pg.goto(U);await pg.wait_for_selector('.in-bt')
        await pg.evaluate("t=>{window.__p=t}",open(AR,encoding='utf8').read())
        r=await pg.ev("()=>{const a=aplicarPack;__sem(7);const e=aplicarPack(JSON.parse(window.__p));if(e.length)return e;bvTermina();S.miPais='URU';usarMiPais();return 0}")
        R[n]=json.loads(await pg.ev(FOTO));t=await pg.ev('()=>partidaTxt().length')
        if n=='hoy':
            print('sin color propio en el paquete',await pg.ev("()=>{const T=Object.values(S.teams).filter(t=>!t.c1);return[T.length,T.filter(t=>COLR[t.p+t.n]).length,T.filter(t=>!COLR[t.p+t.n]).map(t=>t.p+' '+t.n).slice(0,8)]}"))
            print('puestos: cambian al volver a abrir (puCorrige)',await pg.ev("()=>{const J=Object.values(S.jug).flat(),a=J.map(j=>j[12]+j[2]);puCorrige(S.jug);return[J.length,J.filter((j,i)=>j[12]+j[2]!==a[i]).length]}"),
             'con datosPone y puPone',await pg.ev("async()=>{const J=Object.values(S.jug).flat(),a=J.map(j=>j.slice(0,10).join()),q=J.map(j=>j[12]);await datosPone();await puPone();return[S.d26,S.puV,'datos',J.filter((j,i)=>j.slice(0,10).join()!==a[i]).length,'puesto',J.filter((j,i)=>j[12]!==q[i]).length]}"))
        if n!='hoy':
            ig=lambda k:sum(x!=y for x,y in zip(R['hoy'][k],R[n][k]));print(n,'letras de la partida',t,'camisetas distintas',ig('k'),'colores distintos',ig('c'),'ligas con otro promedio',ig('p'),await pg.ev(VE),await pg.ev(PAN),pg.err)
        else:print('hoy letras',t)
        await pg.ev("()=>{ui.tab='equipos';ui.eqPais='URU';render()}");await pg.wait_for_timeout(200);await pg.screenshot(path=AQ+f"img/x-{n.replace(' ','-')}.png");await pg.context.close()
    await b.close()
if __name__=='__main__':
    with Srv(): asyncio.run(main())
