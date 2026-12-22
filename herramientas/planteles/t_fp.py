import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.click('[data-act=tab][data-v=mcClub]');await pg.click('[data-act=ecVer][data-v=fp]');await foto('fp1');await pg.click('[data-act=ecVer][data-v=cuentas]');await foto('fp2')
    print(await ev('''()=>{const a=[fpCuenta()];const o=[];for(const l of ligas().filter(l=>l.tier===1&&contClub(l.p)==='E').slice(0,5)){const c0=S.mc.club,p0=S.mc.pide,E=S.mcEco;const w=l.teams.map(t=>{S.mc.club=t;S.mcEco={};S.mc.pide=mcPide(t);return Math.round(fpCuenta().p)}).sort((a,b)=>a-b);S.mc.club=c0;S.mc.pide=p0;S.mcEco=E;o.push([w[0],w[w.length-1]]);}return JSON.stringify([a,o])}'''))
    r=await ev('''async()=>{S.config.ritmo='todos';const o=[];
      for(let y=0;y<4;y++){S.mc.plata=9e8;let n=0,av='';for(const [j,t] of mrcIdx().a.slice()){if(n>=6)break;if(t===S.mc.club||mrcQuedan(t,j)||valorJ(j,t)>6e7||mcL().length>=30)continue;const I=mrcInfo(t,j);if(I.no2){av=I.no2;if(fpNo())break;continue;}ui.mrcO={t,k:jk(j),m:mrcRed(I.si),r:null};if(!n)av=fpOferta();mrcMover(j,t,S.mc.club,Math.round(I.si));n++;}
        const c=fpCuenta();while(!S.se.fin)jugarFecha();const e=ec(),d=Object.values(S.se.copas).filter(c=>c.def.p==='INT'&&c.teams&&c.teams.includes(S.mc.club)).map(c=>c.def.name);
        o.push([S.year,'compró',n,'%',Math.round(c.p),'final',Math.round(fpCuenta().p),'fp',e.fp,'copas',d.join(),fpAviso().replace(/<[^>]+>/g,' '),av.replace(/<[^>]+>/g,'')]);S.mc.fuera=false;S.mc.ofs=[];S.mc.hasta=S.year+3;nuevaTemporada();}
      ui.mrcO=null;render();return o}''')
    for x in r: print(x)
    await foto('fp3');await pg.click('[data-act=tab][data-v=mcSem]');await foto('fp4')
    k=await ev('''()=>{const x=mrcIdx().a.find(([j,t])=>t!==S.mc.club&&!mrcQuedan(t,j)&&valorJ(j,t)<6e7);ec().fp=0;S.mc.fpv=null;S.mc.plata=2e8;S.jug[S.mc.club].length=26;PLANT.clear();ui.tab='mcMerc';mrcAbrir(x[1],jk(x[0]));render();return 1}''');await foto('fp5')
""",'ESP').replace("[data-act=mcFirma]');await pg.click('[data-act=mcFirma]')","[data-act=mcFirma]');await pg.click('[data-act=mcFirma]')"))
