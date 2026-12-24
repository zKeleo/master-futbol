# los promedios arrancan con 2025 y 2026, y una partida empezada con el paquete viejo recibe los datos una sola vez
import sys;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (844,390)
B.D={'viejo':'/home/claude/pq_v/','v54':'/home/claude/pq26/','v55':'/home/claude/pq27/'}.get(sys.argv[-1],B.D)
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'M S',p:'URU',pu:9,nu:9});mjPrimeras();const t=Object.keys(S.teams).find(t=>S.teams[t].n==='Montevideo Wanderers'),of=S.mjN.of[0];of.t=t;mjArranca(of);S.jug[t]=S.jug[t].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.hasta=2099;canIni();mcMejores();mcBco();ui.tab='mcEq';ui.estT='once';render()}")
    V="()=>mcL().filter(j=>/Cosentino|Crucci|Alberti/.test(j[0])).map(j=>j.slice(0,9).concat(j[12]).join(' '))"
    print(await ev(V))
    TT="()=>{let a=0,b=0,c=0;for(const k in S.jug)for(const j of S.jug[k]){a+=j[7];b+=j[8];c+=j[5];}return [a,b,c,S.d26]}"
    print('total',await ev(TT))
    if sys.argv[-1] in('viejo','v54','v55'): await ev("()=>{delete S.puV;%s}"%('S.d26=1' if sys.argv[-1]=='v54' else 'S.d26=2' if sys.argv[-1]=='v55' else 'delete S.d26'))
    for n in('primera','segunda'):await ev("()=>datosPone()");await pg.wait_for_timeout(1200);print(n,await ev(TT))
    if sys.argv[-1]!='nueva': await ev("()=>{delete S.d26}");await ev("()=>datosPone()");await pg.wait_for_timeout(1200);print('sin marca, otra vez',await ev(TT))
    for l in('uru1','arg1','par1','col1'):print(l,await ev("()=>promedios('"+l+"').map(r=>nombre(r.id)+' '+r.pts+'/'+r.pj+' '+r.prom.toFixed(3)).slice(-5)"))
    await ev("()=>{for(let i=0;i<3;i++){mcMejores();jugarFecha();}ui.rev=null;ui.tab='ligas';ui.liga='uru1';ui.pais='URU';ui.etapa=ui.etT='prom';render()}")
    b=await pg.query_selector_all('button');
    for x in b:
        if 'romedio' in ((await x.text_content()) or ''): await x.click();break
    await foto('prom')
B.corre(c,W,H)
