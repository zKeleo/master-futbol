import asyncio,json,sys
src=open('/home/claude/scripts/v17.py').read().split("    R=await ev(")[0].replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").replace("img/v17-","img/j-")
exec(src+"""
    print(await ev("()=>{const J=S.jug,n=Object.values(J).reduce((a,l)=>a+l.length,0);const D=Object.keys(J).map(t=>S.teams[t].lv-fuerzaJ(J[t]));return{clubes:Object.keys(J).length,jugadores:n,media:D.reduce((a,b)=>a+b,0)/D.length,peor:Math.max(...D.map(Math.abs)),jug:jugTxt().length,todo:partidaTxt().length}}"))
    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();guardarYa();render()}")
    await ev("()=>{ui.fcTab='plantel';abrir('equipo','t1')}");await foto('plantel');await pg.click('button.jf:nth-of-type(9)');await foto('jugador');await pg.click('#panel [data-act=cerrar]')
    await ev("()=>{ui.tab='ligas';render()}");await foto('ligas')
    r=await ev('''()=>{const o=[];for(let k=0;k<12;k++){const a=performance.now();while(!S.se.fin)jugarFecha();const g=S.hist.length?0:0;const top=Object.values(S.hist[S.hist.length-1].gol).slice(0,1);nuevaTemporada();const J=S.jug,ids=Object.keys(J),all=ids.flatMap(t=>J[t]),D=ids.map(t=>S.teams[t].lv-fuerzaJ(J[t])),ed=all.map(edadJ);
      const uru=S.pases.l.filter(x=>[x[3],x[4]].some(t=>S.teams[t].p==='URU')).length;
      o.push([S.year,all.length,'edad '+(ed.reduce((a,b)=>a+b,0)/ed.length).toFixed(1),'pases '+S.pases.n,'uru '+uru,'dif '+(D.reduce((a,b)=>a+Math.abs(b),0)/D.length).toFixed(2),'peor '+Math.max(...D.map(Math.abs)).toFixed(1),'min '+Math.min(...ids.map(t=>J[t].length)),'max '+Math.max(...ids.map(t=>J[t].length)),'txt '+partidaTxt().length,JSON.stringify(top),Math.round(performance.now()-a)+'ms',S.pases.l.slice(0,3).map(x=>x[0]+' '+nombre(x[3])+'>'+nombre(x[4])+' '+plata(x[5])).join('; ')]);}return o}''')
    for x in r: print(x)
    print(await ev('''()=>{const a=performance.now();mercadoJugadores({});return performance.now()-a}'''),'ms mercado')
    await ev("()=>{ui.tab='temporada';while(!S.se.fin)jugarFecha();render()}");await pg.click('[data-act=nueva]');await foto('libro');await pg.click('[data-act=libroFin]');await foto('temp')
    print(await ev('''()=>S.jug.t1.map(j=>j.slice(0,9).join(' ')+' '+(j[10]||[]).map(r=>r.join('/')).join(' ')).slice(0,30)'''))
    print('errores',err);await b.close()
asyncio.run(main())
""")
