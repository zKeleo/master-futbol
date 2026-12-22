import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.set_viewport_size({'width':740,'height':340})
    r=await ev('''()=>{ // sin jugadores del paquete, ocho temporadas
      delete S.jug;armarPlanteles(S);S.config.ritmo='todos';const o=[],m=a=>a.reduce((s,x)=>s+x,0)/a.length,F=Object.values(S.teams).find(t=>t.n==='Flamengo');
      for(let y=0;y<12;y++){const L=Object.values(S.jug).map(l=>l.slice().sort((a,b)=>b[5]-a[5]).slice(0,11)).flat();
        const VV=Object.values(S.teams).map(t=>[t.n+' '+t.p,t.lv,S.jug[t.id].reduce((s,j)=>s+valorJ(j,t.id),0)/1e6]).sort((a,b)=>b[2]-a[2]),T10=VV.slice(0,10),r10=VV.slice(10,40);o.push(['T10',m(T10.map(x=>x[1])).toFixed(1),Math.round(m(T10.map(x=>x[2]))),'10-40',m(r10.map(x=>x[1])).toFixed(1),Math.round(m(r10.map(x=>x[2]))),T10.slice(0,4).map(x=>x[0]+' '+Math.round(x[2])).join(', ')].join(' '));
        o.push([S.year,'nivel',m(Object.values(S.teams).map(t=>t.lv)).toFixed(1),'edad tit',m(L.map(j=>S.year-j[4])).toFixed(1),'Flamengo',F.lv,Math.round(S.jug[F.id].reduce((s,j)=>s+valorJ(j,F.id),0)/1e6),'jug',m(Object.values(S.jug).map(l=>l.length)).toFixed(1)].join(' '));
        while(!S.se.fin)jugarFecha();S.mc.fuera=false;S.mc.ofs=[];S.mc.hasta=S.year+3;nuevaTemporada();}return o}''')
    for x in r:print(x)
""",'URU','sudamerica'))
