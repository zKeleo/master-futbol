import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));P=f'/home/claude/ref/q{W}-'
exec(arma("""    await pg.set_viewport_size({'width':W,'height':H})
    async def f(n): await pg.wait_for_timeout(300);await pg.screenshot(path=P+n+'.png')
    r=await pg.evaluate('c=>__t(c)','''(()=>{localStorage.setItem('master-futbol.prueba','1');S.config.ritmo='todos';const o={dos:0,copas:0,mal:0,golMal:0,part:0,sus:0,err:[],llave:0,exp:0,maxpv:0};
 S.mc.fuera=false;while(!S.se.fin)jugarFecha();S.mc.club=Object.values(S.teams).filter(t=>t.p==='URU').sort((a,b)=>b.lv-a.lv)[0].id;S.mc.hasta=S.year+3;S.mc.fuera=false;S.mc.ofs=[];mcMejores();nuevaTemporada();for(let y=0;y<4;y++){let g=0;while(!S.se.fin&&g++<400){const F=S.se.fecha,pen=!!fePen(),X=(pen||pvLlaves(),pvHoy());if(X&&S.se.copas[X.c]){o.copas++;if(pen)o.dos++;if(X.ida)o.llave++;}
   if(Math.random()<.6&&pvAbrir()){const n0=S.mc.bal[0],p0=pvA();if(p0.c!==X.c)o.err.push('otro torneo');if(pen!==!!S.se.copas[p0.c]&&pen)o.err.push('liga en la parte de copa');p0.st='viv';while(pvA().st!=='fin'){const p=pvA();pvCon(()=>pvMin(p));const q=p.on.findIndex(k=>k&&p.les.includes(k));if(p.cam&&(q>=0||Math.random()<.04)){pvCon(()=>{const i=q>=0?q:1+Math.floor(Math.random()*10);if(!p.on[i])return;const b=pvBanco(p,mcSlots(p.fo)[i][0])[0];if(b)pvCambia(p,i,jk(b));});}if(p.min===50)S.mc.pv=JSON.parse(JSON.stringify(p));}
     const p2=pvCierra();o.part++;o.exp+=p2.ro.length;const G=p2.go.filter(g=>!g[0]).length;if(G!==p2.gm||p2.go.length-G!==p2.gr)o.mal++;if(S.mc.bal[0]!==n0+1)o.err.push('partidos '+n0+' '+S.mc.bal[0]);
     const cl=mcClave(p2.c,p2.h,p2.a,p2.loc?p2.gm:p2.gr,p2.loc?p2.gr:p2.gm),J=jugadosDe(p2.c).filter(x=>mcClave(p2.c,x[1],x[2],x[3],x[4])===cl);if(!J.length)o.err.push('no figura '+cl);
     else if(p2.go.length&&!J.some(x=>{const g=goles(p2.c,...x),mi=mcMio(x[1])?g[0]:g[1],su=mcMio(x[1])?g[1]:g[0];return mi.map(z=>z[1]).join()===p2.go.filter(g=>!g[0]).map(g=>g[3]).join()&&su.map(z=>z[1]).join()===p2.go.filter(g=>g[0]).map(g=>g[3]).join();}))o.golMal++;
     ui.pvf=p2;document.body.insertAdjacentHTML('beforeend','<div id=zz>'+vPv()+'</div>');if(/undefined|NaN|null/.test(document.getElementById('zz').innerHTML))o.err.push('texto raro');document.getElementById('zz').remove();ui.pvf=null;}
   else{delete S.mc.pv;jugarFecha(Math.random()<.5);}
   if(S.se.fecha!==F+(pen?0:1))o.err.push('fecha '+F+' '+S.se.fecha);o.sus+=Object.keys(S.mc.sus||{}).length;if(!S.se.fin&&S.mc.on.some(k=>mcSus(k)))o.err.push('suspendido en los once');
   for(const c in S.se.copas){const C=S.se.copas[c];C.fechas.forEach((f,i)=>{const s=C.plan.slots[i];if(f>S.se.fecha||cuPend(c,f)||!s||C.L||C.n<2)return;const ms=s.k==='g'?C.groups.flatMap(g=>g.rounds[s.md]||[]).map(m=>m[2]!=null):C.ko[s.r]?C.ko[s.r].ties.filter(t=>!t.bye).map(t=>t.legs.length>s.leg):[false];if(ms.some(x=>!x))o.err.push('copa sin jugar '+c+' '+f);});}
  }if(g>=400)o.err.push('no termina');
for(const c in S.se.copas)if(!S.se.copas[c].champ&&S.se.copas[c].teams)o.err.push('copa sin campeon '+c);S.mc.fuera=false;S.mc.hasta=S.year+3;S.mc.ofs=[];nuevaTemporada();}
 o.err=o.err.slice(0,8);o.mc=JSON.stringify(S.mc).length;return o})()''');print(r)
    # roja, lesionado y copa con ida
    await ev("()=>{let n=0;S.config.ritmo='auto';while(n++<250&&!(fePen()||pvLlaves(),(pvHoy()||{}).ida))if(S.se.fin){S.mc.fuera=false;S.mc.hasta=S.year+3;S.mc.ofs=[];nuevaTemporada();}else jugarFecha(true);pvAbrir();ui.rev=null;render()}");await f('previa')
    await ev("()=>{const p=pvA();p.st='viv';p.pa=1;pvCon(()=>{while(p.min<52)pvMin(p);if(p.vac.length<1)pvRoja(p,p.on[2],2,1);if(!p.les.length){p.les.push(p.on[6]);pvDi(p,'le',0,'Se lesionó <b>'+pvAp(p.on[6])+'</b>');}});render()}");await f('roja');await ev("()=>{const p=pvA();ui.pvc={i:p.on.findIndex(k=>k&&p.les.includes(k)),k:null,les:1};render()}");await f('lesion')
    await ev("()=>{ui.pvc=null;const p=pvA();pvSolo(p);ui.pvf=pvCierra();render()}");await f('fin')
    await ev("()=>{ui.pvf=null;ui.rev=null;ui.tab='copas';render()}");await f('copas');await ev("()=>{ui.tab='mcEq';ui.estT='once';render()}");await f('equipo')
    # repetir con un anuncio
    r=await pg.evaluate('c=>__t(c)','''(()=>{const o=[];return[tiHay(),tiAds()]})()''');print(r)
""",'URU','sudamerica'))
