# Mi carrera con la franja de la selección y números grandes: python3 t_sel_car.py ANCHOxALTO
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'))
async def c(pg,ev,foto):
    for p in ['URU','NIR','BIH']:
        await ev("()=>{if(!S.mj){Object.assign(S.mjN,{n:'Maximiliano Etcheverry',pu:9,nu:9,p:'URU'});mjPrimeras();mjArranca(S.mjN.of[0]);}S.mj.p='%s';S.mj.an.pj=487;S.mj.an.g=196;S.mj.an.a=161;S.mj.ct.s=1150000;S.mj.se={an:{pj:122,g:47,a:9},nu:19,tec:50,hin:50,ve:60,ri:[]};ui.tab='mjCar';render()}"%p);await foto('car-'+p)
        print(p,await ev("()=>{const b=q=>document.querySelector(q).getBoundingClientRect(),a=b('.ca-q small'),n=b('.ca-q div>b'),s=b('.ca-s'),u=b('.ca-u');return[Math.round(s.left-Math.max(a.right,n.right)),Math.round(u.left-s.right),Math.round(innerWidth-u.right)]}"))
corre(c,W,H)
