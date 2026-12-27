# Cuatro torneos armados desde la pantalla, exportados, importados por la entrada segura y jugados dos temporadas en las dos copias
import sys;from base import corre
QUE=[a for a in sys.argv[1:] if a in "abcd"] or ["a","b","c","d"]
JUEGA='''async(caso)=>{const P=clone(cdpPack()),z=await cdpPrepara();if(z.mal)return{mal:'preparar: '+z.mal};cdpAcepta();
 const u=new Uint8Array(await CDP.arch.zip.arrayBuffer()),r=await paqEntra(u,null,null);if(r.mal)return{mal:'importar: '+r.mal+' '+(PAQ.det||'')};const Q=PAQ.pk.pk;
 const nor=c=>{const d={};for(const k of Object.keys(c).sort())if(c[k]!=null&&!(Array.isArray(c[k])&&!c[k].length))d[k]=c[k];return JSON.stringify(d,(k,v)=>v&&typeof v==='object'&&!Array.isArray(v)?Object.fromEntries(Object.entries(v).sort()):v);},DEF={cuando:'despues',formato:'eliminacion',grupos:2,pasan:2,gruposIV:false,llavesIV:false,finalUnica:true,cruces:'posicion',orden:'puesto'};
 const dif=[];for(const a of P.competiciones){const b=Q.competiciones.find(x=>x.id===a.id);const A=nor({...(a.type==='copa'?DEF:{}),...a}),B=nor(b||{});if(A!==B)dif.push([a.id,A,B]);}
 const S0=S,o={iguales:!dif.length&&JSON.stringify(P.campeones||{})===JSON.stringify(Q.campeones||{})&&JSON.stringify(P.previas||{})===JSON.stringify(Q.previas||{}),dif:dif.slice(0,1)};
 try{for(const[n,pk]of[['directo',P],['importado',Q]]){S=estadoDesdePack(clone(pk));S.gid='prueba';PLANT.clear();CLAS_DE=null;S.miPais=ligas()[0].p;armarTemporada();o[n]=[];
  for(let y=0;y<2;y++){const antes=Object.fromEntries(ligas().map(l=>[l.id,l.teams.slice()])),hh=S.hist.length?S.hist[S.hist.length-1]:null,dur=Object.fromEntries(Object.entries(S.se.copas).filter(([k,c])=>c.teams).map(([k,c])=>[k,c.teams.slice()]));let g=0;const prom={};while(!S.se.fin&&g++<2000){if(S.se.fecha===S.se.total-1||1){for(const l of ligas())if(l.descenso&&l.descenso!=='anual'&&S.se.fecha>=S.se.ligas[l.id].rounds.length&&!prom[l.id])prom[l.id]=ordenDescenso(l.id);}jugarFecha();}
   const h=S.hist[S.hist.length-1];o[n].push({antes,dur,prom,anterior:hh&&{ligas:Object.fromEntries(Object.entries(hh.ligas).map(([k,l])=>[k,l.tabla.map(r=>r[0])])),copas:Object.fromEntries(Object.entries(hh.copas).map(([k,c])=>[k,[c.champ,c.sub]]))},ligas:Object.fromEntries(Object.entries(h.ligas).map(([k,l])=>[k,{t:l.tabla.map(r=>r[0]),d:l.desc,a:l.asc,camp:l.camp}])),copas:Object.fromEntries(Object.entries(h.copas).map(([k,c])=>[k,{c:c.champ,s:c.sub,fin:c.fin,g:c.promo&&c.promo.g}])),jug:Object.fromEntries(Object.entries(S.se.copas).map(([k,c])=>[k,{t:c.teams,grupos:c.groups&&c.groups.map(g=>g.t),pasan:c.qual,ko:c.ko.map(r=>r.ties.length)}])),et:Object.fromEntries(Object.entries(S.se.ligas).filter(([k,l])=>l.etapas).map(([k,l])=>[k,l.etapas.map(e=>[e.id,e.tipo==='llave'?rankLlave(e):tablasEtapa(l,e).map(t=>t.map(r=>r.id)),e.teams||null,e.dir||0])]))});if(!y)nuevaTemporada();}
  }}catch(e){o.mal='jugar: '+e.message+' '+(e.stack||'').slice(0,300);}finally{S=S0;PLANT.clear();CLAS_DE=null;usarPaises(S0?S0.paises:{});}return o;}'''
def ok(n,b): print('   ',('bien  ' if b else 'MAL   ')+n);return b
async def abre(x,o):  # un país chico, de cero
    r=await x.crea('cero',o);assert r.get('ok'),r
async def juega(x,n):
    r=await x.ev(JUEGA)
    if r.get('mal'): print('  MAL',r['mal']);return None
    ok('importado queda igual',r['iguales'])
    if not r['iguales']: print(r['dif'])
    return r
async def c(x):
    ev,do,toca,sec,sel,pon=x.ev,x.do,x.toca,x.sec,x.sel,x.pon
    if 'a' in QUE:
        print('A. Liga con promedios, dos descensos y repechaje');await abre(x,"{nombre:'Caso A',n:12,liga:'Primera de Prueba'}")
        await toca('[data-act=pkTMas]');await do('nuevo|abajo');await toca('.pk-cl .pk-f',0);await toca('[data-act=pkTSec][data-v=baja]')
        await sel('pon|descenso','promedio');await pon('pon|promTemp',3);await do('repe|cruce');await x.foto('A1-repechaje')
        ids=await ev("()=>cdpC(ui.pk.tor).teams");yy=await ev("()=>CDP.p.H.anio-1")
        await toca('[data-act=pkTPone][data-v="pv|1"]')
        for i,t in enumerate(ids[:12]): await pon(f'previa|{yy}|{t}|0',50-i*3 if i<11 else 40);await pon(f'previa|{yy}|{t}|1',22)
        await x.foto('A2-antes');r=await juega(x,'a')
        if r:
            for k in('directo','importado'):
                for y,T in enumerate(r[k]):
                    L=list(T['ligas']);p,s=sorted(L,key=lambda l:len(T['ligas'][l]['t']),reverse=True)[:2] if len(T['ligas'][L[0]]['t'])!=len(T['ligas'][L[1]]['t']) else L[:2]
                    pr=T['prom'][p];co=list(T['jug'])[0];J=set(T['jug'][co]['t']);ab=T['ligas'][s]['t'];g=T['copas'][co]['c']
                    ok(f'{k} año {y+1}: juegan el repechaje el 10.º del promedio y el 3.º de abajo',J=={pr[9],ab[2]})
                    ok(f'{k} año {y+1}: bajan los dos últimos del promedio'+(' y el que perdió el repechaje' if g==ab[2] else ''),set(T['ligas'][p]['d'])==set(pr[-2:])|({pr[9]} if g==ab[2] else set()))
                    ok(f'{k} año {y+1}: suben los dos primeros'+(' y el que ganó' if g==ab[2] else ''),set(T['ligas'][s]['a'])==set(ab[:2])|({ab[2]} if g==ab[2] else set()))
                ok(k+': la liga sigue con 12 clubes',len(r[k][1]['antes'][p])==12)
    if 'b' in QUE:
        print('B. Copa nacional con tres divisiones');await abre(x,"{nombre:'Caso B',n:10,liga:'Primera'}")
        for _ in range(2): await toca('[data-act=pkTMas]');await do('nuevo|abajo')
        await toca('[data-act=pkTMas]');await do('nuevo|copa');await toca('[data-act=pkTSec][data-v=entran]');await x.foto('B1-cupos')
        await toca('.pk-cl .pk-f',1);await pon('cupo|1|hasta',4);await toca('.pk-cl .pk-f',2);await pon('cupo|2|hasta',2);await x.foto('B2-cupo')
        await sec('juega');await do('pon|llavesIV|1');await do('pon|cruces|sorteo');await x.foto('B3-queda')
        I=await ev("()=>[...cdpLigas()].sort((a,b)=>a.tier-b.tier).map(l=>l.id)");C=await ev("()=>ui.pk.tor");r=await juega(x,'b')
        if r:
            for k in('directo','importado'):
                a,b=r[k];w=lambda t:set(t[I[0]][:10])|set(t[I[1]][:4])|set(t[I[2]][:2])
                ok(f'{k} año 1: 10, 4 y 2 de cada división',set(a['dur'][C])==w(a['antes']) and len(a['dur'][C])==16)
                ok(f'{k} año 2: los de la tabla del año 1',set(b['dur'][C])==w({l:a['ligas'][l]['t'] for l in I}) and b['jug'][C]['ko']==[8,4,2,1])
    if 'c' in QUE:
        print('C. Copa internacional con grupos y el campeón anterior');assert (await x.crea('mundo',"{paises:['URU','ARG','PAR','BOL'],nombre:'Caso C'}")).get('ok')
        await sel('@pais','INT')
        if not await x.pg.locator('[data-v="nuevo|grupos"]').count(): await toca('[data-act=pkTMas]')
        await do('nuevo|grupos');await toca('[data-act=pkTSec][data-v=entran]');await x.foto('C1-cupos');n=await ev("()=>cdpC(ui.pk.tor).fuentes.map(f=>f.liga)")
        for i,l in enumerate(n): await toca('.pk-cl .pk-f',i);await pon(f'cupo|{i}|hasta',{'uru1':4,'arg1':6,'par1':3,'bol1':2}[l])
        C=await ev("()=>ui.pk.tor");await toca('[data-act=pkTPone][data-v="mas|1"]');await do('cupoMas|copa');await sel('cupo|4|copa',C);await sel('cupo|4|sino','bol1');await x.foto('C2-campeon')
        await sec('hist');await toca('[data-act=pkTBu]');uid=await ev("()=>cdpC('uru1').teams[0]");await x.pg.fill('[data-pktb]',await ev("()=>cdpT(cdpC('uru1').teams[0]).n"));await toca(f'#pktRes [data-v="{uid}"]');await x.foto('C3-historia')
        await sec('juega');await pon('pon|grupos',4);await pon('pon|pasan',2);await x.foto('C4-formato');r=await juega(x,'c')
        if r:
            Q={'uru1':4,'arg1':6,'par1':3,'bol1':2}
            for k in('directo','importado'):
                a,b=r[k];w=set(t for l,q in Q.items() for t in a['antes'][l][:q])|{a['antes']['bol1'][2]}
                ok(f'{k} año 1: 4 de Uruguay, 6 de Argentina, 3 de Paraguay, 2 de Bolivia, y el campeón (ya estaba: entra otro de Bolivia)',set(a['dur'][C])==w)
                T={l:a['ligas'][l]['t'] for l in Q};w=set(t for l,q in Q.items() for t in T[l][:q]);ch=a['copas'][C]['c'];w|={ch} if ch not in w else {T['bol1'][2]}
                ok(f'{k} año 2: el campeón adentro'+(' (no había clasificado por su liga)' if ch not in [t for l,q in Q.items() for t in T[l][:q]] else ''),set(b['dur'][C])==w and ch in b['dur'][C])
                ok(f'{k}: 4 grupos de 4, pasan 8',[len(g) for g in b['jug'][C]['grupos']]==[4]*4 and len(b['jug'][C]['pasan'])==8 and b['jug'][C]['ko']==[4,2,1])
    if 'd' in QUE:
        print('D. Apertura, Clausura y final');await abre(x,"{nombre:'Caso D',n:10,liga:'Liga de Prueba'}")
        await toca('[data-act=pkTSec][data-v=juega]');await do('eMedida');E='input[data-pkt="eNom|0"]';await pon('eNom|0','Apertura');await do('e|0|vueltas|1');await toca('[data-v="ab|mas"]');await pon('eTit|0','Torneo Apertura')
        await toca('[data-v="et|+"]');await do('eMas|todos');await pon('eNom|1','Clausura');await x.foto('D1-clausura')
        await toca('[data-v="et|+"]');await do('eMas|llave');await pon('eNom|2','Final');await x.foto('D2-final')
        await sel('entra|2|0|e','e1');await pon('entra|2|0|hasta',1);await do('entra|2|0|mas');await sel('entra|2|1|e','e2');await pon('entra|2|1|hasta',1);await sel('e|2|serieF','2');await toca('[data-v="ab|mas"]');await do('e|2|directo|e1');await do('e|2|directo|e2');await x.foto('D3-directo');await toca('.pkt-h [data-v="et|"]');await x.foto('D4-queda')
        print('   ',await ev("()=>JSON.stringify([cdpC(ui.pk.tor).campeon,cdpC(ui.pk.tor).etapas])"));L=await ev("()=>ui.pk.tor");r=await juega(x,'d')
        if r:
            for k in('directo','importado'):
                for y,T in enumerate(r[k]):
                    e={q[0]:q for q in T['et'][L]};ap,cl=e['e1'][1][0][0],e['e2'][1][0][0];f=e['e3'];ca=T['ligas'][L]['t'][0];tit=dict((q[0],q[1]) for q in T['ligas'][L]['camp'])
                    ok(f'{k} año {y+1}: '+('ganó las dos, campeón sin final' if ap==cl else 'final entre los dos ganadores'),(f[3]==1 and ca==ap) if ap==cl else set(f[2])=={ap,cl} and ca==f[1][0]);ok(f'{k} año {y+1}: el Apertura da título',tit.get('Torneo Apertura')==ap)
if __name__=="__main__": corre(c)
