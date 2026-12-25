src=open('/home/claude/scripts/v17.py').read()
src=src.replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").replace('v17-','merc-')
i=src.index("await pg.click('.bv-pk[data-v=mundo]')")
exec(src[:i]+r"""await pg.wait_for_timeout(400)
    ok=lambda n,x:print(('ok   ' if x else 'MAL  ')+n)
    tab=lambda t:pg.click(f'[data-act=tab][data-v={t}]')
    corta=lambda:pg.evaluate("(()=>{const o=[];if(document.documentElement.scrollWidth>innerWidth)o.push('scroll horizontal');document.querySelectorAll('#vista button,#vista b,#vista h2,#vista p,#vista span,#vista select').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>innerWidth+1||r.left<-1))o.push(e.textContent.slice(0,30));});document.querySelectorAll('#vista button,#vista select').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.height<43.5)o.push(r.height+' '+e.textContent.slice(0,20))});return o})()")
    await ev("()=>{window.__dup=()=>{const c={};for(const t in S.jug)for(const j of S.jug[t]){const k=jk(j);(c[k]=c[k]||[]).push(t);}return Object.entries(c).filter(x=>x[1].length>1).map(x=>x[0]);};window.__min=()=>Object.keys(S.jug).filter(t=>S.jug[t].length<18||S.jug[t].filter(j=>j[2]==='P').length<2).length;}")
    await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.elige',timeout=30000);await pg.click('.pais[data-v=URU]');await pg.click('[data-act=miPais]')
    await nueva('mc');await pg.wait_for_selector('.bv-pk[data-v=sudamerica]');await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.mc-dt',timeout=30000)
    await pg.fill('.mc-form input','Bruno Olivera');await pg.click('[data-act=mcAClub]');await pg.click('[data-act=mcVerClubes]');await pg.click('.mc-c:not(:disabled) >> nth=0');await pg.click('[data-act=mcFirma]');await pg.click('[data-act=mcFirma]')
    await ev("()=>{S.config.ritmo='todos'}");dup0=set(await ev("()=>__dup()"));min0=await ev("()=>__min()");print('repetidos de fabrica',len(dup0),'clubes ya cortos',min0)
    # buscador
    await tab('mcMerc');await foto('1lista');print('cortado',await corta())
    print('ms',await ev("()=>{const o=[];const t=f=>{const a=performance.now();f();o.push(Math.round(performance.now()-a));};MRC=null;t(mrcBusca);mrcQ().q='rodriguez';t(mrcBusca);t(mrcBusca);mrcQ().q='';mrcQ().or='te';t(mrcBusca);mrcQ().p='BRA';t(mrcBusca);Object.assign(mrcQ(),{or:'nv',p:'',q:''});return[MRC.a.length,...o]}"))
    await pg.select_option('.mrc-f select','A');await pg.click('[data-act=mrcMas]');await foto('2filtros');print('cortado',await corta())
    await pg.fill('.mrc-b input','suarez');await pg.wait_for_timeout(200);print('suarez',await pg.evaluate("[...document.querySelectorAll('#mrcL .mf .no')].slice(0,4).map(x=>x.textContent)"));await pg.fill('.mrc-b input','zzzz');await pg.wait_for_timeout(200);await foto('3nada')
    await pg.click('[data-act=mrcTodos]');await pg.fill('.mrc-b input','');await pg.select_option('.m2-p [data-f=al]','1');await pg.click('[data-act=mrcMas]')
    # oferta: que digan que no, tres veces
    await pg.click('#mrcL button.mf >> nth=3');await pg.click('.fj>.btn');await foto('4oferta');print('cortado',await corta())
    await ev("()=>{const j=mrcJ(ui.mrcO),I=mrcInfo(ui.mrcO.t,j);mrcMonto(I.no*.6)}");await foto('5baja');await pg.click('[data-act=mrcMandar]');await foto('6no')
    ok('rechazo',await ev("()=>ui.mrcO.r.t==='no'"));await pg.click('[data-act=mrcOtra]');await pg.click('[data-act=mrcMandar]');await pg.click('[data-act=mrcOtra]');await pg.click('[data-act=mrcMandar]');ok('sin mas ofertas',await pg.query_selector('[data-act=mrcOtra]') is None)
    await ev("()=>{ui.mrcO.r=null;render()}");await foto('7tope');ok('tope de 3',await pg.query_selector('[data-act=mrcMandar]') is None);await pg.click('[data-act=mrcVolver]')
    # piden mas y pagarlo
    r=await ev("()=>{const R=Math.random;for(const[j,t]of mrcBusca()){const I=mrcInfo(t,j);if(I.no2||I.si*1.1>S.mc.plata*.6)continue;mrcAbrir(t,jk(j));ui.mrcO.m=mrcRed(I.no+(I.si-I.no)*.5);Math.random=()=>.5;mrcMandar();Math.random=R;render();if(ui.mrcO.r.t==='pide')return[j[0],I.dice,ui.mrcO.r.m];}}");print('piden',r);await foto('8pide')
    r=await ev("()=>{const O=ui.mrcO,p=S.mc.plata,c=mrcCaja(O.t),x=O.r.m,n=mcL().length,R=Math.random;Math.random=()=>0;mrcMandar(true);suCierra();Math.random=R;render();return[O.r.t,p-S.mc.plata===x,S.teams[O.t].cj-c===x,mcL().length===n+1,!S.jug[O.t].some(j=>jk(j)===O.k),!!mcJ(O.k)]}");ok('compra '+str(r),all(r));await foto('9comprado');await pg.click('[data-act=mrcVolver]')
    r=await ev("()=>{const R=Math.random;for(const[j,t]of mrcBusca()){const I=mrcInfo(t,j);if(I.no2||I.si*1.1>S.mc.plata)continue;mrcAbrir(t,jk(j));ui.mrcO.m=mrcRed(I.si*1.1);Math.random=()=>.99;mrcMandar();if(suEs())suCierra();Math.random=R;render();return ui.mrcO.r.t}}");ok('el jugador no quiere '+str(r),r=='nj');await foto('10nj');await pg.click('[data-act=mrcVolver] >> nth=0')
    # ofrecer uno y responder
    await pg.click('[data-act=mrcVender]');await foto('11vender');print('cortado',await corta())
    await ev("()=>{const R=Math.random;S.mc.of=[];for(const j of mcL().slice().sort((a,b)=>b[5]-a[5])){if(mrcOferta(jk(j)))break;}for(const j of mcL().slice().sort((a,b)=>b[5]-a[5]).slice(2,8))if(S.mc.of.length<2)mrcOferta(jk(j));S.mc.vt.push(jk(mcL()[5]));render()}");await foto('12vender2')
    await tab('mcSem');await foto('13semana');print('of',await ev("()=>S.mc.of.map(o=>[o.k,nombre(o.t),o.m,plata(valorJ(mcJ(o.k),S.mc.club))])"));await pg.click('[data-act=mrcResp]');await foto('14responder');print('cortado',await corta())
    r=await ev("()=>{const o=mrcOf()[0],m=o.m,R=Math.random;let n=0;Math.random=()=>n++?.1:.9;mrcResponder('mas');Math.random=()=>.6;Math.random=R;render();return[!!ui.mrcR,ui.mrcR&&ui.mrcR.r&&ui.mrcR.r.t,o.c,o.m-m]}");print('pedir mas',r);await foto('15contra')
    await ev("()=>{ui.mrcR=null;if(!mrcOf().length)for(const j of mcL())if(mrcOferta(jk(j)))break;const o=mrcOf()[0];ui.tab='mcSem';ui.mrcR={k:o.k};render()}")
    r=await ev("()=>{const o=mrcOf()[0],p=S.mc.plata,c=mrcCaja(o.t),n=mcL().length;ui.mrcR={k:o.k};mrcResponder('si');render();return[S.mc.plata-p===o.m,c-S.teams[o.t].cj===o.m,mcL().length===n-1,S.jug[o.t].some(j=>jk(j)===o.k),!S.mc.on.includes(o.k),S.mc.on.every(k=>k&&mcJ(k))]}");ok('venta '+str(r),all(r));await foto('16vendido');await pg.click('[data-act=mrcReemp]');await foto('17reemplazo')
    # media temporada: fuera de la ventana, abre, y los goles viejos no cambian
    await ev("()=>{jugarFecha();jugarFecha();ui.tab='mcMerc';render()}");await foto('18cerrado');await pg.click('#mrcL button.mf >> nth=1');await pg.click('.fj>.btn');await foto('19cerrado');await pg.click('[data-act=mrcVolver]')
    r=await ev('''()=>{let n=0;while(!mrcVentana().ab&&!S.se.fin){jugarFecha();n++;}const foto=()=>{const o={};for(const cid of[...Object.keys(S.se.ligas),...Object.keys(S.se.copas)])for(const x of jugadosDe(cid))o[mrcCl(cid,...x)]=JSON.stringify(goles(cid,...x).map((g,k)=>g.map(([i,mi])=>plantel(x[k+1],S.year)[i].n+mi)));return o;};
      const A=foto(),L0=tablaGoleadores(mcLiga().id).slice(0,30).map(x=>x.nom+x.n).join(),R=Math.random,he=[];S.mc.plata=5e8;
      // tres compras a los que mas goles hicieron y dos ventas, incluida una de uno que jugo
      const gol=tablaGoleadores(mcLiga().id).filter(x=>x.t!==S.mc.club).slice(0,3).map(x=>[x.t,jk(S.jug[x.t][x.i])]);
      gol.push([gol[0][0],jk(S.jug[gol[0][0]].filter(j=>j[2]==='A'&&!gol.some(g=>g[1]===jk(j)))[0])]);while(mcL().length>24)mcL().splice(mcL().findIndex(j=>j[2]!=='P'&&!S.mc.on.includes(jk(j))),1);Math.random=()=>0;for(const[t,k]of gol){he.push(mrcInfo(t,S.jug[t].find(j=>jk(j)===k)).no2);ui.mrcO={t,k,m:9e7,r:null};mrcMandar();if(suEs())suCierra();he.push(ui.mrcO.r&&ui.mrcO.r.t);}Math.random=R;ui.mrcO=null;
      const v=tablaGoleadores(mcLiga().id).filter(x=>x.t===S.mc.club&&x.i>=0).map(x=>jk(S.jug[x.t][x.i]));let ve=0;for(const k of v){if(ve>1)break;S.mc.of=S.mc.of.filter(o=>o.k!==k);const o=mrcOferta(k,true);if(o){ui.mrcR={k};mrcResponder('si');ve++;}}ui.mrcR=null;
      const B=foto(),L1=tablaGoleadores(mcLiga().id).slice(0,30).map(x=>x.nom+x.n).join();window.__A=A;window.__foto=foto;const C1=Object.keys(A).filter(k=>A[k]!==B[k]).length;
      jugarFecha();jugarFecha();const nue=S.mc.mr.cg[gol[0][0]];he.push('tramos '+(nue&&nue.W.length));const D=foto(),C2=Object.keys(A).filter(k=>A[k]!==D[k]);S.mc.plata=2e6;render();return{fecha:S.se.fecha,L:S.se.L,jugadas:n,he,ve,partidos:Object.keys(A).length,cambian:C1,cambian2:C2.length,mios:C2.filter(k=>k.split('|').includes(S.mc.club)).length,tabla:L0===L1,cg:Object.keys(S.mc.mr.cg).length,peso:JSON.stringify(S.mc.mr).length,of:S.mc.of.length,vino:S.mc.mr.vino}}''');print(r)
    await tab('mcSem');await foto('20mitad');print('alto',await pg.evaluate("document.documentElement.scrollHeight"));print('cortado',await corta());print('repetidos nuevos',set(await ev("()=>__dup()"))-dup0)
    # guardar y volver a abrir
    r=await ev("()=>{const t=partidaTxt(),s=JSON.parse(t);return s.jug[S.mc.club].length===mcL().length&&s.jug[S.mc.club].every((j,i)=>jk(j)===jk(mcL()[i]))}");ok('se guarda el plantel nuevo',r)
    ob=await ev("()=>{const s=new Map();let d=0,n=0;for(const t in S.jug)for(const j of S.jug[t]){n++;if(s.has(j))d++;s.set(j,t);}return[n,d]}");ok('ninguno en dos clubes '+str(ob),ob[1]==0)
    r=await ev('''()=>{const o=[];let pl=0;for(let y=0;y<4;y++){let of=0;while(!S.se.fin){jugarFecha();of+=mrcOf().length;}render();const L=mcL();o.push([S.year,nombre(S.mc.club),plata(S.mc.plata),L.length,L.filter(j=>j[2]==='P').length,'ofertas vistas '+of,lv(S.mc.club),__min()]);nuevaTemporada();ui.libro=false;ui.tab='mcSem';render();o.push(['pretemporada',mrcOf().map(x=>nombre(x.t)+' '+x.k+' '+plata(x.m)+' / '+plata(valorJ(mcJ(x.k),S.mc.club)))]);
      const b=mrcBusca().find(([j,t])=>{const I=mrcInfo(t,j);return!I.no2&&I.si*1.02<S.mc.plata&&I.p>.3});if(b){const p=S.mc.plata;mrcAbrir(b[1],jk(b[0]));ui.mrcO.m=mrcRed(mrcInfo(b[1],b[0]).si*1.02);mrcMandar();for(let q=0;q<4&&suEs();q++)suCierra();o.push(['compra',b[0][0],ui.mrcO.r.t,p-S.mc.plata,S.pases.l.some(x=>x[0]===b[0][0]&&x[4]===S.mc.club)]);ui.mrcO=null;}}render();return o}''')
    for x in r: print(x)
    print('repetidos nuevos',set(await ev("()=>__dup()"))-dup0,'clubes cortos',await ev("()=>__min()"),'en mi club',await ev("()=>{const s=new Set(mcL().map(jk));return[s.size,mcL().length]}"))
    print('chances',await ev("()=>{const o={};for(const p of['','A'])for(const al of[true,false]){Object.assign(mrcQ(),{pu:p,al,q:''});for(const[j,t]of mrcBusca()){const d=mrcInfo(t,j).dice.split(':')[0];o[d.slice(0,28)]=(o[d.slice(0,28)]||0)+1;}}return o}"))
    # tablet
    await pg.set_viewport_size({'width':1180,'height':820});await ev("()=>{Object.assign(mrcQ(),{pu:'',al:true,q:''});ui.tab='mcMerc';ui.mrcO=null;render()}");await foto('t1lista');await pg.click('#mrcL button.mf >> nth=2');await pg.click('.fj>.btn');await foto('t2oferta')
    await ev("()=>{if(!mrcOf().length)for(const j of mcL())if(mrcOferta(jk(j)))break;ui.tab='mcSem';ui.mrcR={k:mrcOf()[0].k};render()}");await foto('t3responder')
    print('errores',err);await b.close()
asyncio.run(main())
""")
