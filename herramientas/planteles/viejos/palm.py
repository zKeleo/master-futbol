import asyncio
S=open('/home/claude/scripts/v17.py').read().split("    R=await ev(")[0]
SNAP='''()=>{const h=document.documentElement.cloneNode(true);h.querySelectorAll('script').forEach(e=>e.remove());return h.outerHTML}'''
exec(S.replace("async def foto(n): await","async def foto(n):\n      open(f'/home/claude/img/pal-{n}.html','w').write(await pg.evaluate(SNAP));await")+"""
    await ev("()=>{S.config.ritmo='todos';for(let k=0;k<4;k++){while(!S.se.fin)jugarFecha();if(k<3)nuevaTemporada()}ui.tab='palmares';ui.palComp='uru1';render()}")
    await foto('1');await pg.click('[data-act=cajaPal]');await foto('2');await pg.click('.desp .conts button:nth-child(2)');await pg.click('.desp-paises .chip:nth-child(4)');await pg.click('.desp-comps button');await foto('3');await pg.click('[data-act=cajaPal]');await foto('4')
    await pg.click('[data-v=historica]');await pg.click('[data-act=cajaPal]');await foto('5')
    print(err,await pg.evaluate("document.documentElement.scrollWidth-innerWidth"));await b.close()
asyncio.run(main())
""")
