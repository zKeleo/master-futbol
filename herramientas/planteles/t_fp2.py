import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    r=await ev('''async()=>{S.config.ritmo='todos';const o=[];
      for(let y=0;y<14;y++){const c0=Math.round(fpCuenta().p);let n=0;for(const [j,t] of mrcIdx().a.slice()){if(n>=2||S.mc.plata<2e6)break;if(t===S.mc.club||mrcQuedan(t,j)||mcL().length>=28)continue;const v=valorJ(j,t);if(v>S.mc.plata*.5||j[5]<S.teams[S.mc.club].lv)continue;const I=mrcInfo(t,j);if(I.no2||I.p<.5)continue;if(fpCuenta(I.si,valorDe(j[5],j[5],27,S.teams[S.mc.club])).p>70)continue;mrcMover(j,t,S.mc.club,Math.round(I.v));n++;}
        const c1=Math.round(fpCuenta().p);while(!S.se.fin)jugarFecha();const e=ec();
        o.push([S.year,'inicio',c0,'compró',n,c1,'final',Math.round(fpCuenta().p),'fp',e.fp,'nivel',Math.round(lv(S.mc.club)),ecP(S.mc.plata),'mejor de la liga',Math.round(Math.max(...mcLiga().teams.map(lv))),'venta',(nuevaV=>nuevaV)('')].join(' '));S.mc.fuera=false;S.mc.ofs=[];S.mc.hasta=S.year+3;nuevaTemporada();if(ec().vd.length)o.push('   vendió '+ec().vd.map(x=>x[0]+' '+plata(x[2])).join(', ')+' queda '+ecP(S.mc.plata));}
      render();return o}''')
    for x in r: print(x)
""",'BEL'))
