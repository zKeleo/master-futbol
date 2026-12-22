src=open('/home/claude/scripts/v17.py').read().split("    R=await ev(")[0].replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").split("    await pg.click('.pais[data-v=URU]")[0]
exec(src+"""
    await pg.click('.pais[data-v=URU]');await pg.click('[data-act=miPais]')
    r=await ev('''()=>{const o=[],y0=S.year,med=()=>{const A=Object.entries(S.jug).flatMap(([t,l])=>l.map(j=>[t,j])),n=k=>A.filter(x=>x[1][5]>=k).length,g=A.filter(x=>x[1][11]===undefined&&0),top=A.slice().sort((a,b)=>b[1][5]-a[1][5]||valorJ(b[1],b[0])-valorJ(a[1],a[0])).slice(0,4).map(([t,j])=>j[0]+' '+edadJ(j)+' '+j[3]+' '+j[5]+' '+nombre(t));const u=A.filter(x=>x[1][3]==='URU'),U=u.sort((a,b)=>b[1][5]-a[1][5]).slice(0,4).map(([t,j])=>j[0]+' '+edadJ(j)+' '+j[5]+' '+nombre(t));return{y:S.year,n:A.length,s90:n(90),s85:n(85),s80:n(80),s75:n(75),sub21:A.filter(x=>edadJ(x[1])<=21).length,val:Math.round(Math.max(...A.map(x=>valorJ(x[1],x[0])))/1e6),reales:A.filter(x=>REAL.has(x[1][0]+x[1][4])).length,top,U};};
      const REAL=new Set(Object.values(S.jug).flat().map(j=>j[0]+j[4]));o.push(med());S.config.ritmo='todos';for(let k=1;k<=30&&performance.now()<1e9;k++){while(!S.se.fin)jugarFecha();nuevaTemporada();if(k%5===0)o.push(med());}return o}''')
    for x in r: print(x)
    print(err);await b.close()
asyncio.run(main())
""")
