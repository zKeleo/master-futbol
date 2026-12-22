src=open('/home/claude/scripts/t_mc.py').read();i=src.index("await pg.click('[data-act=mcIr]')")
exec(src[src.index('exec(')+5:0] if False else open('/home/claude/scripts/v17.py').read().replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").replace('v17-','lib-').split("    await pg.click('.pais[data-v=URU]")[0]+"""
    await pg.click('.pais[data-v=URU]');await pg.click('[data-act=miPais]');await ev("()=>{S.config.ritmo='todos';for(let i=0;i<5;i++){while(!S.se.fin)jugarFecha();if(i<4)nuevaTemporada();}ui.tab='temporada';render()}")
    await pg.click('[data-act=nueva]');await foto('1');await pg.click('[data-act=lpTab][data-v=ret]');await foto('2');await pg.click('[data-act=lpPais][data-v=TODOS]');await foto('3');await pg.click('[data-act=lpTab][data-v=pas]');await foto('4')
    print(await ev("()=>[JSON.stringify(S.pases).length,S.pases.r.length,S.pases.c.length,Object.keys(S.pases.b).length]"),err);await b.close()
asyncio.run(main())
""")
