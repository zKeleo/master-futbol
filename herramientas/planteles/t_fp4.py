import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    r=await ev('''async()=>{S.config.ritmo='todos';const o=[];
      for(let y=0;y<5;y++){const e0=ec();mcMover('compras',-3e8,'x');S.mc.plata=9e7;const l0=mcLiga();while(!S.se.fin)jugarFecha();const h=S.hist[S.hist.length-1],id=Object.keys(h.ligas).find(k=>h.ligas[k].tabla.some(r=>r[0]===S.mc.club));
      o.push([S.year,l0.name,l0.tier,'id',id,comp(id)&&comp(id).tier,'hay',fpHay(),'fp',ec().fp,Math.round(fpCuenta().p),mcPos(S.mc.club),mcLiga().name,'fuera',JSON.stringify(S.mc.fpv||0),'copas int',Object.values(S.se.copas).filter(c=>c.def.p==='INT'&&c.teams&&c.teams.includes(S.mc.club)).length].join(' '));S.mc.fuera=false;S.mc.ofs=[];S.mc.hasta=S.year+3;nuevaTemporada();}return o}''')
    for x in r: print(x)
"""))
