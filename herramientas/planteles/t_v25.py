import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.set_viewport_size({'width':740,'height':340})
    for t in ('copas','palmares','armado'):
        await ev("()=>{ui.tab='copas';render()}");await pg.click(f'.mc-otras [data-v={t}]') if t!='copas' else None;await pg.wait_for_timeout(200);await foto('s_'+t)
    await ev("()=>{ui.tab='inicio';render()}");await foto('s_ini')
    r=await ev('''()=>{ // sin jugadores del paquete, ocho temporadas
      delete S.jug;armarPlanteles(S);S.config.ritmo='todos';const o=[],m=a=>a.reduce((s,x)=>s+x,0)/a.length,F=Object.values(S.teams).find(t=>t.n==='Flamengo');
      for(let y=0;y<12;y++){const L=Object.values(S.jug).map(l=>l.slice().sort((a,b)=>b[5]-a[5]).slice(0,11)).flat();
        o.push([S.year,'nivel',m(Object.values(S.teams).map(t=>t.lv)).toFixed(1),'edad tit',m(L.map(j=>S.year-j[4])).toFixed(1),'Flamengo',F.lv,Math.round(S.jug[F.id].reduce((s,j)=>s+valorJ(j,F.id),0)/1e6),'jug',m(Object.values(S.jug).map(l=>l.length)).toFixed(1)].join(' '));
        while(!S.se.fin)jugarFecha();S.mc.fuera=false;S.mc.ofs=[];S.mc.hasta=S.year+3;nuevaTemporada();}return o}''')
    for x in r:print(x)
""",'URU','sudamerica'))
