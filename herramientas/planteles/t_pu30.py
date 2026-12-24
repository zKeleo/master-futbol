# una partida empezada con los paquetes de antes (v57) recibe los puestos revisados al abrirla, una sola vez
import sys;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
B.D='/home/claude/'+(sys.argv[1] if len(sys.argv)>1 else 'fd/pq_antes')+'/'
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'M S',p:'URU',pu:9,nu:9});mjPrimeras();const t=Object.keys(S.teams).find(t=>S.teams[t].n==='Montevideo Wanderers'),of=S.mjN.of[0];of.t=t;mjArranca(of);S.jug[t]=S.jug[t].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.hasta=2099;canIni();mcMejores();mcBco();render()}")
    P="n=>{const o=[];for(const k in S.jug)if(S.teams[k]&&S.teams[k].n===n)for(const j of S.jug[k])o.push(j[0]+' '+j[2]+' '+puDe(j).split('').map(c=>PUS[c][0]).join('/'));return o.slice(0,14)}"
    print('puV',await ev("()=>S.puV"));
    for n in('Colo-Colo','Colón','Boca Juniors'):print(n,await ev('()=>('+P+')('+repr(n)+')'))
    a=await ev("()=>Object.values(S.jug).flat().map(j=>j[12]).join()")
    await ev("()=>escArregla()");await pg.wait_for_timeout(1500);print('después puV',await ev("()=>S.puV"))
    for n in('Colo-Colo','Colón','Boca Juniors'):print(n,await ev('()=>('+P+')('+repr(n)+')'))
    b=await ev("()=>Object.values(S.jug).flat().map(j=>j[12]).join()");x,y=a.split(','),b.split(',');print('cambian',sum(p!=q for p,q in zip(x,y)),'de',len(x),'vacíos',y.count(''))
    print(await ev("()=>{let r=[];for(const k in S.jug)for(const j of S.jug[k])if((j[2]==='P')!==(j[12]==='0'))r.push(j[0]);return r.slice(0,5)}"))
    await ev("()=>{ui.tab='mcEq';ui.estT='once';render()}");await foto('pu30')
B.corre(c,1024,768)
