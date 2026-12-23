# Que el equipo no gane de más por tus jugadas: el mismo partido muchas veces, con el motor de Mi club y con el de Mi jugador.  python3 t_mjug_bal.py [paquete] [pais]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
PQ=sys.argv[1] if len(sys.argv)>1 else 'sudamerica';PA=sys.argv[2] if len(sys.argv)>2 else 'URU'
async def c(pg,ev,foto):
    await ev("()=>{window.S0=JSON.stringify(S)}")
    await ev("async()=>{if(window.CON_JUGADAS)await mjCarga()}")
    print('jugadas.js',await ev("async()=>{await mjCarga();return[mjHay(),!!(window.Jugadas&&Jugadas.resuelve)]}"))
    for pu in [9,7,5,2,0]:
        r=await pg.evaluate('a=>__t("(a)=>__bal(a)")(a)',[pu,PA]) if False else await pg.evaluate('c=>__t(c)','''(()=>{const pu=%d;S=normalizar(JSON.parse(window.S0));PLANT.clear();CLAS_DE=null;mjBorr();Object.assign(S.mjN,{n:'Mateo Silvera',p:'%s',pu,es:0,nu:9});mjPrimeras();mjArranca(S.mjN.of[1]);
          const L0=S.teams[S.mc.club].lv+2;S.mj.q=mjNace(pu,0,L0);S.mj.tec=95;mjPone();S.mj.pl=null;const m=S.mc,t=m.club,R=ligas().find(l=>l.teams.includes(t)).teams.filter(x=>x!==t),N=700,o={a:[0,0,0,0,0],b:[0,0,0,0,0],n:[],yo:0,as:0,no:0,mi:0,xm:0,xg:0};
          for(const q of['a','b'])for(let i=0;i<N;i++){m.en={};S.mj.pl=null;S.se.fecha=1;mjOnce();const r=R[i%%R.length],loc=i%%2,p=pvNuevo('x',loc?t:r,loc?r:t,0),yo=p.mj;if(q==='a')p.mj=null;while(p.st!=='fin')(q==='b'?mjMin:pvMin)(p,true);
            const z=o[q],d=p.gm-p.gr;z[0]+=p.gm;z[1]+=p.gr;z[2]+=d>0;z[3]+=d===0;z[4]+=d<0;if(q==='b'){o.n[yo.n]=(o.n[yo.n]||0)+1;o.yo+=p.go.filter(g=>!g[0]&&g[1]===yo.k).length;o.as+=p.as[yo.k]||0;o.no+=p.no[yo.k]||0;o.mi+=pvJugo(p,yo.k);o.xm+=yo.xm;o.xg+=yo.xg;}}
          const f=x=>x.map(v=>+(v/N).toFixed(3));return{pu,club:f(o.a),yo:f(o.b),jugadas:o.n.map(v=>Math.round(100*(v||0)/N)),gol:+(o.yo/N).toFixed(3),asist:+(o.as/N).toFixed(3),nota:+(o.no/N).toFixed(2),min:Math.round(o.mi/N),xm:+(o.xm/N).toFixed(3),xg:+(o.xg/N).toFixed(3)};})()'''%(pu,PA))
        print(PQ,'puesto',r['pu'],'| Mi club (gf gc g e p)',r['club'],'| Mi jugador',r['yo'],'| jugadas por partido 0..6 en %',r['jugadas'],'gol',r['gol'],'asist',r['asist'],'nota',r['nota'],'min',r['min'],'esperado mejor/prom',r['xm'],r['xg'])
corre(c,844,390,PQ)
