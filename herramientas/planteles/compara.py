import asyncio,sys
PK=sys.argv[1] if len(sys.argv)>1 else 'sudamerica';PA=sys.argv[2] if len(sys.argv)>2 else 'URU';N=int(sys.argv[3]) if len(sys.argv)>3 else 40
src=open('/home/claude/scripts/v17.py').read().split("    R=await ev(")[0].replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").replace("data-v=mundo","data-v="+PK).replace("data-v=URU","data-v="+PA)
exec(src+"""
    r=await ev('''()=>{const t0=JSON.stringify(S),out={};for(const modo of['solo','jug']){S=normalizar(JSON.parse(t0));if(modo==='solo'){for(const t of Object.values(S.teams))t.lv=t.base;delete S.jug;}PLANT.clear();S.config.ritmo='todos';const m0=Object.values(S.teams).reduce((a,t)=>a+t.lv,0)/Object.keys(S.teams).length,ls=ligas().filter(l=>l.tier===1),desv=()=>{const o={};for(const l of ls){const v=l.teams.map(t=>S.teams[t].lv),m=v.reduce((a,b)=>a+b,0)/v.length;o[l.p]=+Math.sqrt(v.reduce((a,b)=>a+(b-m)**2,0)/v.length).toFixed(1);}return o;},d0=desv();
      const a=performance.now();for(let k=0;k<%d;k++){while(!S.se.fin)jugarFecha();nuevaTemporada();}const seg=(performance.now()-a)/1000;
      const res={};for(const l of ls.slice(0,12)){const c={};for(const h of S.hist){const L=h.ligas[l.id];if(!L)continue;const x=(L.camp&&L.camp.length?L.camp[L.camp.length-1][1]:L.tabla[0][0]);c[x]=(c[x]||0)+1;}res[l.p]=Object.entries(c).sort((p,q)=>q[1]-p[1]).slice(0,5).map(([t,n])=>nombre(t)+' '+n).join(', ')+' ('+Object.keys(c).length+' distintos)';}
      const di=Object.values(S.teams).map(t=>t.lv-t.base);out[modo]={nivelMedio:[+m0.toFixed(1),+(Object.values(S.teams).reduce((a,t)=>a+t.lv,0)/Object.keys(S.teams).length).toFixed(1)],desvLiga:[d0,desv()],lejosDeSuBase:+(di.reduce((a,b)=>a+Math.abs(b),0)/di.length).toFixed(1),seg:+seg.toFixed(1),res};}return out}''')
    for m in r:
        x=r[m];print('==',m,'nivel',x['nivelMedio'],'lejos',x['lejosDeSuBase'],'seg',x['seg']);print('  dispersión',x['desvLiga'][0],'->',x['desvLiga'][1])
        for p in x['res']: print('  ',p,x['res'][p])
    print('errores',err);await b.close()
asyncio.run(main())
"""%N)
