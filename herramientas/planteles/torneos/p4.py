# con el dedo (el juego adentro del marco del celular), y lo que no estaba en los cuatro casos: cada dos años, copas que se excluyen, tabla partida desde cero, duplicar, ordenar
import base,json
from casos import JUEGA
async def c(x):
    ev,do,toca,sec,sel,pon=x.ev,x.do,x.toca,x.sec,x.sel,x.pon
    ok=lambda n,b:print('   ',('bien  ' if b else 'MAL   ')+n)
    await x.crea('cero',"{nombre:'Caso E',n:12,liga:'Primera'}");L=await ev("()=>cdpLigas()[0].id")
    await toca('[data-act=pkTSec][data-v=juega]');await do('modelo|liguilla');await toca('.pkt-pa',1);await sel('e|1|arrastra','nada');await toca('.acciones [data-act=pkTVol]')
    await do('copia');n=await ev("()=>[cdpLigas().length,cdpT(cdpLigas()[1].teams[0]).n,cdpLigas()[1].etapas[1].arrastra,cdpLigas()[1].teams.length]");ok('duplicar una liga: clubes nuevos y el mismo formato '+str(n),n[0]==2 and n[2]=='nada' and n[3]==12)
    await toca('[data-act=pkTDes]');ok('deshacer la copia',await ev("()=>cdpLigas().length")==1)
    await toca('[data-act=pkTMas]');await do('nuevo|copa');A=await ev("()=>ui.pk.tor");await toca('[data-act=pkTMas]');await do('nuevo|copa');B=await ev("()=>ui.pk.tor")
    await toca('[data-act=pkTSec][data-v=base]');await sel('sin',A);await do('cada|n|2');
    await toca('.acciones [data-act=pkTVol]');await toca(f'.pk-cl [data-v={A}]');await toca('[data-act=pkTSec][data-v=entran]');await toca('.pk-cl .pk-f',0);await pon('cupo|0|hasta',5)
    await sec('juega');await sec('entran');await x.toca('.acciones [data-act=pkTVol]');o0=await ev("()=>pkTLista('MIO').map(c=>c.id)")
    await do('mueve|1');e=await ev("()=>[ui.pk.err,pkTLista('MIO').map(c=>c.id)]");ok('no deja poner la que se excluye antes: '+e[0],bool(e[0]) and e[1]==o0)
    Y=await ev("()=>CDP.p.H.anio");r=await ev(JUEGA)
    if r.get('mal'):print('MAL',r);return
    ok('importado queda igual (con “empiezan de cero”)',r['iguales']);
    if not r['iguales']:print(r['dif'])
    a,b=r['importado'];T=a['antes'][L];ok('la copa A lleva a los 5 primeros',set(a['dur'][A])==set(T[:5]));ok('la B, a los que no están en la A',set(a['dur'][B])==set(T[5:]));ok('la B no se juega el segundo año',B not in b['dur'] and A in b['dur'])
    et=dict((q[0],q[1]) for q in a['et'][L]);an=set(et['reg'][0][:6]);ok('la tabla partida separa a los 6 primeros',set(et['lig'][0])==an)
    # escribir y tocar enseguida
    await toca('[data-act=pkTSec][data-v=base]');await x.pg.locator('input[data-pkt="nombre"]').fill('Copa del Puerto');await toca('.pkt .tabs [data-v=juega]');await x.pg.wait_for_timeout(200);z=await ev("()=>[cdpC(ui.pk.tor).name,ui.pk.ts,ui.pk.v]");ok('escribir el nombre y tocar otra solapa: '+str(z),z[0]=='Copa del Puerto' and z[1]=='juega')
if __name__=='__main__': base.corre(c)
