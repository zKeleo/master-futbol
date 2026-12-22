# simula Mi club con clubes elegidos y muestra las cuentas por año. Uso: t_eco.py PAQUETE PAIS "club:liga,club:liga" AÑOS modo(nada|obras)
import asyncio,sys,json # el que juega acá pone siempre a los que mejor están, no compra ni vende
PK,PA,CL,N=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]);MODO=sys.argv[5] if len(sys.argv)>5 else 'nada';REP=int(sys.argv[6]) if len(sys.argv)>6 else 1
src=open('/home/claude/scripts/v17.py').read().split("    R=await ev(")[0].replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").replace("data-v=mundo","data-v="+PK).replace("data-v=URU","data-v="+PA)
JS="""()=>{S.config.ritmo='todos';const t0=JSON.stringify(S),out=[];
 const pedidos=PEDIDOS;const lista=pedidos[0]==='*'?ligas().filter(l=>l.p===pedidos[1]||pedidos[1]==='*').flatMap(l=>[.05,.35,.65,.95].map(x=>l.teams.slice().sort((a,b)=>S.teams[b].lv-S.teams[a].lv)[Math.floor(x*(l.teams.length-1))])):pedidos.map(x=>Object.values(S.teams).find(t=>t.n===x&&t.p==='PAIS').id);
 for(const id of lista)for(let rr=0;rr<REPITE;rr++){S=normalizar(JSON.parse(t0));PLANT.clear();S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(id);const e0=ec(),F=[];
  for(let k=0;k<ANOS;k++){const ini=S.mc.plata,v=valorJug(id),lga=mcLiga();while(!S.se.fin){mcMejores();jugarFecha();if('MODO'==='obras')for(const q in EC_INS){if(!ec().ob[q]&&ec().ins[q]<5&&S.mc.plata>ecCosto(q)*1.5)ecObra(q);}}
   const h=S.mc.his[S.mc.his.length-1],e=ec(),s=ecSuma(e.an);F.push({y:S.se.year,liga:lga.name,tier:lga.tier,pos:h&&h.pos,ok:h&&h.ok,v,lv:lv(id),ent:s[0],sal:s[1],fin:S.mc.plata,an:{...e.an},ins:Object.values(e.ins).join(''),hin:e.hin,ge:e.ge[1]?e.ge[0]/e.ge[1]:0,i0:e.i0});nuevaTemporada();}
  out.push({n:nombre(id),F});}
 return out;}""".replace('PEDIDOS',json.dumps(CL.split(','))).replace('PAIS',PA).replace('ANOS',str(N)).replace('MODO',MODO).replace('REPITE',str(REP))
exec(src+"""
    r=await ev(JS);json.dump(r,open('/home/claude/img/eco-'+PK+'-'+MODO+'.json','w'));f=lambda v:f'{v/1e6:9.2f}'
    if CL[0]!='*' and REP==1:
      for x in r:
        print('==',x['n'],'(US$ M)  mueve',f(x['F'][0]['i0']));print('  año liga pos nivel  plantel     entra      sale     saldo      caja  gente hinchada instalaciones')
        for a in x['F']:print(' ',a['y'],a['tier'],f"{a['pos']:3}",f"{a['lv']:4}",f(a['v']),f(a['ent']),f(a['sal']),f(a['ent']-a['sal']),f(a['fin']),f"{a['ge']:7.0f} {a['hin']:.2f} {a['ins']}")
        a=x['F'][0];print('   primer año por rubro, % de lo que entra:',{k:round(v/a['ent']*100) for k,v in a['an'].items()})
    else:
      import statistics as st
      G=collections.defaultdict(list)
      for x in r:
        for a in x['F']:G['sale campeón' if a['pos']==1 else 'cumple' if a['ok'] else 'no cumple'].append((a['ent']-a['sal'])/a['ent']);G['todos'].append((a['ent']-a['sal'])/a['ent'])
      for k,v in G.items():q=sorted(v);print(k,len(v),'saldo/ingresos: p10 %.0f%% mediana %.0f%% p90 %.0f%%'%tuple(100*q[int(len(q)*z)] for z in(.1,.5,.9)))
      for i in range(0,N,3):v=sorted((x['F'][i]['ent']-x['F'][i]['sal'])/x['F'][i]['ent'] for x in r);print('año',i+1,'mediana %.0f%%'%(100*st.median(v)))
      c=[x['F'][-1]['fin']/x['F'][0]['i0'] for x in r];c.sort();print('caja al final / lo que mueve en un año: min %.2f p25 %.2f med %.2f p75 %.2f max %.2f'%(c[0],c[len(c)//4],st.median(c),c[len(c)*3//4],c[-1]),' en rojo al final',sum(z<0 for z in c),'de',len(c))
    print('errores',err);await b.close()
asyncio.run(main())
""")
