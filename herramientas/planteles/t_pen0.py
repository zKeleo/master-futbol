# Un partido de copa que se define por penales: final del partido y lista de resultados
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.set_viewport_size({'width':844,'height':390})
    r=await ev(r'''()=>{localStorage.setItem('master-futbol.prueba','1');const L=[];let n=0;
      for(let i=0;i<120&&!L.length;i++){if(S.se.fin)break;const f=S.se.fecha;jugarFecha();n++;
        for(const id in S.se.copas){const c=S.se.copas[id];(c.ko||[]).forEach((R,r)=>R&&R.ties.forEach(t=>{if(t.pen)L.push([id,r,nombre(t.a),nombre(t.b),JSON.stringify(t.legs),JSON.stringify(t.pen),f]);}));}}
      return[n,S.se.fecha,L.slice(0,4)];}''');print(r)
    print(await ev("()=>[Object.keys(ui),JSON.stringify(ui.rev||null).slice(0,600)]"))
    await pg.wait_for_timeout(500);await pg.screenshot(path='/tmp/pn0.png')
""",'URU','sudamerica'))
