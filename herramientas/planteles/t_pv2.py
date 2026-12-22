import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));P=f'/home/claude/ref/q{W}-'
exec(arma("""    await pg.set_viewport_size({'width':W,'height':H})
    async def f(n): await pg.wait_for_timeout(300);await pg.screenshot(path=P+n+'.png')
    r=await pg.evaluate('c=>__t(c)','''(()=>{localStorage.setItem('master-futbol.prueba','1');S.config.ritmo='todos';const o={dos:0,copas:0,mal:0,golMal:0,part:0,sus:0,err:[],llave:0,exp:0,maxpv:0};
 S.mc.fuera=false;while(!S.se.fin)jugarFecha();S.mc.club=Object.values(S.teams).filter(t=>t.p==='URU').sort((a,b)=>b.lv-a.lv)[0].id;S.mc.hasta=S.year+3;S.mc.fuera=false;S.mc.ofs=[];mcMejores();nuevaTemporada();for(let y=0;y<4;y++){while(!S.se.fin){const F=S.se.fecha,X=(pvLlaves(),pvHoy());if(X.length>1)o.dos++;for(const x of X)if(S.se.copas[x.c]){o.copas++;if(x.ida)o.llave++;}
   if(Math.random()<.6&&pvAbrir()){const n0=S.mc.bal[0];let v=0;while(true){const p=pvA();p.st='viv';while(p.min<90){pvCon(()=>pvMin(p));const q=p.on.findIndex(k=>k&&p.les.includes(k));if(p.cam&&(q>=0||Math.random()<.04)){pvCon(()=>{const i=q>=0?q:1+Math.floor(Math.random()*10);if(!p.on[i])return;const b=pvBanco(p,mcSlots(p.fo)[i][0])[0];if(b)pvCambia(p,i,jk(b));});}if(Math.random()<.02)p.act=Math.floor(Math.random()*3)-1;if(p.min===50)S.mc.pv=JSON.parse(JSON.stringify(p));if(S.mc.pv!==p)break;}
        if(pvA().min<90)continue;o.maxpv=Math.max(o.maxpv,JSON.stringify(pvA()).length);const p2=pvCierra();v++;o.part++;o.exp+=p2.ro.length;
        const G=p2.go.filter(g=>!g[0]).length;if(G!==p2.gm||p2.go.length-G!==p2.gr)o.mal++;
        if(S.mc.pvH&&S.mc.pvH.length){pvAbrir();continue;}
        const cl=mcClave(p2.c,p2.h,p2.a,p2.loc?p2.gm:p2.gr,p2.loc?p2.gr:p2.gm),J=jugadosDe(p2.c).filter(x=>(x[1]===p2.h&&x[2]===p2.a||x[1]===p2.a&&x[2]===p2.h)&&mcClave(p2.c,x[1],x[2],x[3],x[4])===cl);if(!J.length)o.err.push('no figura '+cl);
        else if(p2.go.length&&!J.some(x=>{const g=goles(p2.c,...x);const mi=mcMio(x[1])?g[0]:g[1],su=mcMio(x[1])?g[1]:g[0];return mi.map(z=>z[1]).join()===p2.go.filter(g=>!g[0]).map(g=>g[3]).join()&&su.map(z=>z[1]).join()===p2.go.filter(g=>g[0]).map(g=>g[3]).join();})){o.golMal++;o.err.push('gol '+JSON.stringify([p2.c,p2.go,J,S.mc.gl[cl],plantel(p2.r).length]));}
        ui.pvf=p2;document.body.insertAdjacentHTML('beforeend','<div id=zz>'+vPv()+'</div>');if(/undefined|NaN|null/.test(document.getElementById('zz').innerHTML))o.err.push('texto raro '+document.getElementById('zz').innerHTML.match(/.{40}(undefined|NaN|null).{20}/)[0]);document.getElementById('zz').remove();ui.pvf=null;break;}
     if(S.mc.bal[0]!==n0+v)o.err.push('partidos '+n0+' '+v+' '+S.mc.bal[0]);}
   else{delete S.mc.pv;jugarFecha();}
   if(S.se.fecha!==F+1)o.err.push('fecha '+F+' '+S.se.fecha);o.sus+=Object.keys(S.mc.sus||{}).length;if(S.mc.on.some(k=>mcSus(k)))o.err.push('suspendido en los once');}
  for(const c in S.se.copas)if(!S.se.copas[c].champ&&S.se.copas[c].teams)o.err.push('copa sin campeon '+c);S.mc.fuera=false;S.mc.hasta=S.year+3;S.mc.ofs=[];nuevaTemporada();}
 o.err=o.err.slice(0,8);o.mc=JSON.stringify(S.mc).length;return o})()''');print(r)
    # roja, lesionado y copa con ida
    await ev("()=>{let n=0;S.config.ritmo='auto';while(n++<250&&!(pvLlaves(),pvHoy().some(x=>x.ida)))if(S.se.fin){S.mc.fuera=false;S.mc.hasta=S.year+3;S.mc.ofs=[];nuevaTemporada();}else jugarFecha();pvAbrir();ui.rev=null;render()}");await f('previa')
    await ev("()=>{const p=pvA();p.st='viv';p.pa=1;pvCon(()=>{while(p.min<52)pvMin(p);if(p.vac.length<1)pvRoja(p,p.on[2],2,1);if(!p.les.length){p.les.push(p.on[6]);pvDi(p,'le',0,'Se lesionó <b>'+pvAp(p.on[6])+'</b>');}});render()}");await f('roja');await ev("()=>{const p=pvA();ui.pvc={i:p.on.findIndex(k=>k&&p.les.includes(k)),k:null,les:1};render()}");await f('lesion')
    await ev("()=>{ui.pvc=null;const p=pvA();pvSolo(p);ui.pvf=pvCierra();render()}");await f('fin')
    await ev("()=>{ui.pvf=null;ui.rev=null;ui.tab='copas';render()}");await f('copas');await ev("()=>{ui.tab='mcEq';ui.estT='once';render()}");await f('equipo')
    # repetir con un anuncio
    r=await pg.evaluate('c=>__t(c)','''(()=>{const o=[];return[tiHay(),tiAds()]})()''');print(r)
""",'URU','sudamerica'))
