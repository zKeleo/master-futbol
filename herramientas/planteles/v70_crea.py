# el creador: modelo, imagen propia, varias por nombre, exportar y volver a importar; y verla al jugar
import asyncio,json
from base import corre
async def a(pg,ev):
    await ev("()=>{window.__img=async(col,n)=>{const c=document.createElement('canvas');c.width=300;c.height=420;const g=c.getContext('2d');g.fillStyle=col;g.beginPath();g.arc(150,150,120,0,7);g.fill();g.fillRect(120,240,60,160);const b=await new Promise(r=>c.toBlob(r,'image/png'));return new File([b],n,{type:'image/png'})}}")
    print(await ev("""async()=>{await cdpNuevo('paquete',{pk:mmArma(5),nombre:'Prueba copas'});const L=[...CDP.p.C.values()].filter(c=>c.p==='URU'||c.p==='INT').map(c=>[c.id,c.name]);const id=L.find(x=>/copa/i.test(x[1]))[0];
      const r1=await cdpTrofeo(id,await __img('#d33','x.png'));const o=CDP.p.C.get(L[0][0]);
      const r2=await cdpTrofeos([await __img('#3d3',L[0][1]+'.png'),await __img('#33d','cualquiera.png')],'URU');
      const r3=await cdpTrofeo(id,new File(['<svg onload=alert(1)>'],'x.png',{type:'image/png'}));
      const pk=cdpPack(),c=pk.competiciones.filter(c=>c.trofeo).map(c=>[c.id,String(c.trofeo).slice(0,24),String(c.trofeo).length]);
      window.__id=id;return JSON.stringify([L.length,id,r1,r2,r3,c])}"""))
    print(await ev("""async()=>{const pk=JSON.parse(JSON.stringify(cdpPack()));const e=aplicarPack(pk);delete S.sinElegir;S.miPais='URU';usarMiPais();S.config.ritmo='todos';ui.pk=null;ajustarUi();await new Promise(r=>setTimeout(r,1500));
      while(!S.se.fin)await jugarFecha(true);nuevaTemporada();while(!S.se.fin)await jugarFecha(true);guardarYa();const f=trFoto(__id);await hiCola;await hiGuarda();const L=await hisLista();
      return JSON.stringify([e,comp(__id).trofeo.slice(0,20),Object.keys(f),f.i&&f.i.length,L.map(x=>[x.n,x.ti.map(t=>t.f&&(t.f.i?'img':t.f.m))])])}"""))
    await ev("()=>{ui.tab='copas';ui.copa=__id;render()}");await pg.wait_for_timeout(600);await pg.screenshot(path='c-r1-844.png')
    await pg.reload();await pg.wait_for_timeout(3500);print('tras recargar',await ev("()=>S.comps.filter(c=>c.trofeo).map(c=>[c.id,String(c.trofeo).slice(0,12),Object.keys(trFoto(c.id))])"))
asyncio.run(corre(None,a))
async def b(pg,ev):
    await ev("()=>{const F=S.mj.fs;F.camp=true;F.l='Brasileirão Série A';F.cop=['Copa do Brasil'];ui.tab='temporada';render()}");await pg.wait_for_timeout(600);await pg.screenshot(path='c-r2-844.png');print(await ev("()=>ui.tab"))
asyncio.run(corre('mj',b,partida=json.load(open('largo-mj.json'))['L']))
