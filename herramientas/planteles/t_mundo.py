import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    print('elegido',await ev('''()=>[Object.keys(S.jug).length,Object.values(S.jug).reduce((a,l)=>a+l.length,0),S.mc.club,mcLiga().name]'''))
    await foto('mu1')
    r=await ev('''async()=>{S.config.ritmo='todos';const o=[];for(let y=0;y<3;y++){let t=performance.now();while(!S.se.fin)jugarFecha();const a=performance.now()-t;t=performance.now();render();const c=performance.now()-t;t=performance.now();S.mc.fuera=false;S.mc.ofs=[];S.mc.hasta=S.year+3;nuevaTemporada();const b=performance.now()-t;t=performance.now();guardarYa();o.push([S.year,'temporada ms',Math.round(a),'dibujar',Math.round(c),'año nuevo',Math.round(b),'guardar',Math.round(performance.now()-t),'MB',(JSON.stringify(S).length/1e6).toFixed(1)].join(' '));}render();return o}''')
    for x in r: print(x)
    await foto('mu2');await pg.reload();await pg.wait_for_timeout(2500);print(await ev('()=>[S.year,S.mc&&S.mc.club,!!S.jug]'))
""",'URU','mundo'))
