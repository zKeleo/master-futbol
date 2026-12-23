# Carreras completas de Mi jugador, sin pantallas: python3 t_mjug_sim.py PAQUETE PAIS CUANTAS [puestos]. Mide nivel por edad, goles, notas y clubes
import sys,json;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
PQ=sys.argv[1] if len(sys.argv)>1 else 'sudamerica';PA=sys.argv[2] if len(sys.argv)>2 else 'URU';N=int(sys.argv[3]) if len(sys.argv)>3 else 2;PU=[int(x) for x in (sys.argv[4] if len(sys.argv)>4 else '9').split(',')]
JS=r'''(()=>{window.__carrera=(como,pu,PA)=>{
 const val=x=>x.p*(x.g||.12)+(x.gc?-(1-x.p)*x.gc:0);
 MJ_VA=J=>{if(como==='medio')return Math.floor(Math.random()*3);const nt=(i,z)=>mjRes(J,i,z,.2).nota,L=J.op.map((x,i)=>[i,J.gen?val(x):x.p*nt(i,true)+(1-x.p)*nt(i,false)]).sort((a,b)=>b[1]-a[1]);return Math.random()<.25?L[1][0]:como==='bueno'?L[0][0]:L[2][0];};
 delete S.mc;delete S.mj;S.hist=[];mjBorr();Object.assign(S.mjN,{n:'Mateo Silvera',p:PA,pu,es:como==='malo'?2:0,nu:9});mjPrimeras();const O0=S.mjN.of;mjArranca(O0[como==='malo'?0:O0.length-1]);
 const R=[],E=[];let jugd={};const t0=performance.now();
 while(!S.mj.ret){
  while(!S.se.fin){const M=S.mj,e=mjEn(),O=mjOps();
   M.sel=como==='bueno'?(e<62?'des':M.tec<42&&Math.random()<.6?'tec':O[Math.random()<.5?0:1]):como==='medio'?(e<50?'des':O[Math.floor(Math.random()*4)]):O[Math.floor(Math.random()*3)];
   if(M.le){ui.mjL=como==='bueno'?'esp':'des';mjCura();}
   const v=S.mc.pv;jugarFecha();}
  const M=S.mj,h=M.his[M.his.length-1];R.push([mjEdad(),h.nv,h.pj,h.g,h.a,h.no,Math.round(S.teams[h.t].lv),h.pos,(h.camp?1:0)+h.cop.length,nombre(h.t),S.teams[h.t].p,Math.round(M.te),Math.round(M.tec),Math.round(M.hin),M.of?M.of.length:0,Math.round(100*(M.fs.an.mi/90)/Math.max(1,S.mc.bal[0]))]);
  if(Object.values(S.jug).flat().filter(j=>j[13]).length!==1)E.push('no hay un solo yo');if(R.length>30){E.push('no termina');break;}
  if(mjEdad()>=36&&como!=='bueno'||mjEdad()>=37){mjRetiro();break;}
  const O=M.of||[];if(!O.length){nuevaTemporada();continue;}
  const o=como==='malo'?O.slice().sort((a,b)=>S.teams[b.t].lv-S.teams[a.t].lv)[0]:como==='medio'?O.slice().sort((a,b)=>b.s-a.s)[0]:O.slice().sort((a,b)=>(b.d>=-3)-(a.d>=-3)||S.teams[b.t].lv-S.teams[a.t].lv)[0];mjFirma(o);
 }
 return{R,E,se:S.mj.se&&{y:S.mj.se.y0-S.mj.y0+17,ve:S.mj.se.ve,pj:S.mj.se.an.pj,g:S.mj.se.an.g,no:+(S.mj.se.an.no/Math.max(1,S.mj.se.an.nn)).toFixed(2)},ms:Math.round((performance.now()-t0)/R.length),peso:JSON.stringify(S).length};};})()'''
async def c(pg,ev,foto):
    await ev("()=>{window.S0=JSON.stringify(S)}");await ev("async()=>{await mjCarga()}");await pg.evaluate('c=>__t(c)',JS);tot={}
    for como in (sys.argv[5].split(',') if len(sys.argv)>5 else ['bueno','medio','malo']):
        for k in range(N):
            for pu in PU:
                r=await pg.evaluate('a=>__t("(a)=>{S=normalizar(JSON.parse(window.S0));PLANT.clear();CLAS_DE=null;usarPaises(S.paises);return __carrera(a[0],a[1],a[2])}")(a)',[como,pu,PA])
                if r['E']: print('ERROR',r['E'])
                tot.setdefault(como,[]).append(r['R'])
                R=r['R'];print(como,pu,'ms/año',r['ms'],'nv',[x[1] for x in R][::2],'pico',max(x[1] for x in R),'club',max(x[6] for x in R),'| sel',r['se'],'| g',sum(x[3] for x in R),'a',sum(x[4] for x in R),'pj',sum(x[2] for x in R),'nota %.2f'%(sum(x[5]*x[2] for x in R)/max(1,sum(x[2] for x in R))),'tít',sum(x[8] for x in R),'|',' > '.join(dict.fromkeys(f'{x[9]} {x[6]}' .rsplit(' ',1)[0] for x in R)))
                if N*len(PU)==1:
                    for x in R: print('   ',x)
    await ev("()=>{MJ_VA=null;ui.tab='mjCar';ui.rev=null;render()}");await foto('sim-carrera')
corre(c,844,390,PQ)
