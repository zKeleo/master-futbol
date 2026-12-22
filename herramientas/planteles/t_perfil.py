import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    print('perfil al principio',await ev('()=>JSON.stringify(PF)'))
    r=await ev('''()=>{S.config.ritmo='todos';const o=[];for(let y=0;y<3;y++){while(!S.se.fin)jugarFecha();o.push([S.year,PF.mc,PF.pj,PF.g,PF.ti,PF.lg.join(' ')].join(' | '));S.mc.fuera=false;S.mc.hasta=S.year+3;S.mc.ofs=[];nuevaTemporada();}ui.tab='inicio';render();return o}''')
    for x in r:print(x)
    print('suma del técnico',await ev('()=>[S.mc.his.length,S.mc.his.reduce((a,h)=>a+h.b[0],0),S.mc.his.reduce((a,h)=>a+h.b[1],0)]'))
    await foto('pf0');await pg.click('[data-act=pfAbre]');await foto('pf1');await pg.click('[data-act=pfLg][data-v=int]');await foto('pf2')
    await pg.click('[data-act=pfEdit]');await pg.fill('.pf-ed input','Keleo');await pg.press('.pf-ed input','Tab');await pg.click('[data-act=pfC][data-id=c2] >> nth=3');await pg.click('[data-act=pfPat][data-v="1"]');await foto('pf3')
    await pg.click('.casa');await pg.click('.casa');await foto('pf4');await pg.click('[data-act=cfAbre]');await pg.wait_for_timeout(700);await foto('cf1');await pg.click('[data-act=cfRitmo][data-v=toque]');await pg.click('[data-act=cfAnim]')
    print('ajustes',await ev("()=>[S.config.ritmo,JSON.stringify(AJ),reduceMov(),document.documentElement.className]"));await pg.click('[data-act=cfPacks]');await foto('cf2');await pg.click('[data-act=cfBorra]');await pg.wait_for_timeout(300);print('paquetes',await ev('()=>JSON.stringify(ui.bvTengo)'));await pg.click('.casa');await pg.click('[data-act=cfCred]');await foto('cf3');await pg.click('.casa');await pg.click('.casa')
    # como si el perfil no existiera todavía: suma lo que ya estaba jugado en las dos partidas
    await ev("()=>{localStorage.removeItem('master-futbol.perfil');guardarYa()}");await pg.reload();await pg.wait_for_timeout(500);await pg.screenshot(path='/home/claude/img/mc-carga.png');await pg.wait_for_timeout(2500);print('de nuevo',await ev('()=>JSON.stringify(PF)'))
    await pg.set_viewport_size({'width':667,'height':331});await pg.click('[data-act=pfAbre]');await foto('pf6');await pg.set_viewport_size({'width':1180,'height':820});await foto('pf7')
""",'URU','sudamerica'))
