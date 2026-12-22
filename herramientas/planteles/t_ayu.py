import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    print('sin tienda: hay',await ev('()=>[tiHay(),!!document.querySelector("[data-act=tiAbrir]"),document.querySelectorAll(".ti-an").length]'))
    await ev('''()=>{S.config.ritmo='todos';while(S.se.fecha<6)jugarFecha();const k=S.mc.on[9],k2=S.mc.on[10];S.mc.les[k]=S.se.fecha+5;S.mc.nov=[{k:'les',j:k,d:5}];ui.tab='mcSem';render();}''');await foto('a1')
    await pg.click('[data-act=tiLes]');await foto('a2');await pg.click('[data-act=tiPlan][data-v=esp]');await pg.click('[data-act=tiCura]');await foto('a3')
    print('especial',await ev('()=>[Object.values(S.mc.les).map(x=>x-S.se.fecha),S.mc.cu,S.mc.tr]'))
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');const k=S.mc.on.find(k=>k&&!mcLes(k)&&!S.mc.tr[k]&&mcJ(k)[2]!=='P');S.mc.les[k]=S.se.fecha+7;S.mc.nov=[{k:'les',j:k,d:7}];render()}")
    await pg.click('[data-act=tiLes]');await pg.click('[data-act=tiPlan][data-v=inf]');await foto('a4');await pg.click('[data-act=tiMenos]');await pg.wait_for_timeout(300);await foto('a5');await pg.wait_for_timeout(3300);await foto('a6');await pg.click('[data-act=tiCura]')
    print('infiltrado',await ev('()=>[S.mc.inf]'))
    # repetir
    r=await ev('''()=>{const o=[];let hechos=0,iguales=0,otros=0,mejor=0,peor=0,y0=S.year;const jg=()=>{if(pvAbrir()){pvSolo(pvA());pvCierra();}else jugarFecha(true);despuesDeJugar();ui.tab='mcSem';render();};
      for(let i=0;i<120;i++){if(S.se.fin){S.mc.ofs=[];S.mc.fuera=false;S.mc.hasta=S.year+3;nuevaTemporada();}jg();if(!tiPuede())continue;const f=S.se.fecha,mira=()=>{const q={};for(const id in S.se.ligas)(S.se.ligas[id].rounds[f-1]||[]).forEach(m=>q[id+m[0]+m[1]]=[m[2],m[3],mcMio(m[0])||mcMio(m[1])]);return q;},a=mira(),pt=()=>{const u=TI_P.u,d=u[1]===S.mc.club?u[3]-u[4]:u[4]-u[3];return Math.sign(d);},p0=pt(),fin0=S.se.fin;tiRepite();if(pvA()){pvSolo(pvA());pvCierra();}hechos++;const b=mira();for(const k in a){if(a[k][2])continue;otros++;if(a[k][0]===b[k][0]&&a[k][1]===b[k][1])iguales++;}const p1=pt();if(p1>p0)mejor++;if(p1<p0)peor++;if(S.se.fecha!==f)o.push('fecha mal');if(fin0!==S.se.fin)o.push('fin mal');}
      o.push(['temporadas',S.year-y0,'repetidos',hechos,'otros iguales',iguales+'/'+otros,'mejor',mejor,'peor',peor,JSON.stringify(S.mc.rep)].join(' '));ui.ti=null;return o}''');print(r)
    await ev("()=>{S.mc.rep=null;for(let i=0;i<40;i++){if(S.se.fin){S.mc.ofs=[];S.mc.fuera=false;S.mc.hasta=S.year+3;nuevaTemporada();}if(pvAbrir()){pvSolo(pvA());pvCierra();}else jugarFecha(true);if(tiPuede()&&TI_P.u[3]+TI_P.u[4]>1)break;}ui.rev=null;ui.tab='mcSem';render()}")
    await foto('a7');await pg.click('[data-act=tiVer]');await foto('a8');await pg.click('[data-act=tiRep]');await pg.wait_for_timeout(3600);await foto('a9');await pg.click('[data-act=pvYa]')
    # tienda
    await pg.click('[data-act=tab][data-v=inicio]');await foto('b0');await pg.click('[data-act=tiAbrir]');await foto('b1')
    p0=await ev('()=>S.mc.plata');await pg.click('[data-act=tiCompra][data-v=inv]');await foto('b2');await pg.click('[data-act=tiSi]');await foto('b3');print('inversor',p0,await ev('()=>[S.mc.plata,rtExtra(),ec().an.inversor]'))
    await pg.click('[data-act=tiCompra][data-v=ojo]');await pg.click('[data-act=tiSi]');print('ojeador',await ev('()=>S.mc.can.map(c=>c.j[6])'))
    await ev("()=>{mcL().slice(3,6).forEach(j=>S.mc.les[jk(j)]=S.se.fecha+4);render()}");await foto('b4');await pg.click('[data-act=tiCompra][data-v=san]');await pg.click('[data-act=tiSi]');print('sanos',await ev('()=>tiMal().length'))
    for k in ['sin','jefe']:
        await pg.click(f'[data-act=tiCompra][data-v={k}]');await pg.click('[data-act=tiSi]')
    await foto('b5');print('lugares',await ev('()=>[ptLugares(),tiCompras()]'));await pg.click('[data-act=tiOculta]');await foto('b6');print('oculta',await ev('()=>tiAds()'));await pg.click('[data-act=tiOculta]');await pg.click('[data-act=tiCerrar]')
    await pg.click('[data-act=partidas]');await foto('b7');await ev("()=>{localStorage.removeItem('master-futbol.compras-prueba');ui.partidas=false;render()}")
    # obra, juvenil y oferta
    await ev("()=>{S.mc.plata=5e7;ec().ob={};ecObra('pre');ui.tab='mcClub';ui.ecV='ins';ui.ecK='pre';render()}");await foto('c1');o0=await ev('()=>ec().ob.pre');await pg.click('[data-act=tiObra]');await pg.wait_for_timeout(3500);print('obra',o0,await ev('()=>[ec().ob.pre,!!document.querySelector("[data-act=tiObra]")]'))
    await ev("()=>{ui.tab='mcCan';ui.canT='oj';S.mc.can.length=4;render()}");await foto('c2');await pg.click('[data-act=tiJuv]');await pg.wait_for_timeout(3500);print('juvenil',await ev('()=>[S.mc.can.length,S.mc.juv]'));await foto('c3')
    await ev('''()=>{if(!S.se.fin)while(!S.se.fin)jugarFecha();S.mc.ofs=[];S.mc.fuera=false;S.mc.hasta=S.year+3;nuevaTemporada();S.mc.plata=5e7;const M=mcL();if(M.length>27)M.length=27;PLANT.clear();const x=mrcIdx().a.find(([j,t])=>t!==S.mc.club&&!mrcQuedan(t,j)&&valorJ(j,t)<8e6);ui.tab='mcMerc';mrcAbrir(x[1],jk(x[0]));const O=ui.mrcO,q=mrcVentana().id+'|'+O.t+'|'+O.k;mrcEstado().int[q]={n:3,x:1};O.r={t:'nj',tx:'prefiere quedarse'};render()}''');await foto('c4');await pg.click('[data-act=tiOferta]');await pg.wait_for_timeout(3500);await foto('c5')
    print('desborde',await ev("()=>[document.documentElement.scrollWidth-innerWidth]"))
""",'URU','sudamerica'))
