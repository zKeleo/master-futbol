exec(open('/home/claude/scripts/v17.py').read().split("    R=await ev(")[0].replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").split("    await pg.click('.pais[data-v=URU]")[0]+"""
    await pg.click('.pais[data-v=URU]');
    async def guarda(n):
        await foto(n);h=await pg.evaluate("(()=>{const d=document.documentElement.cloneNode(true);d.querySelectorAll('script,link[rel=manifest]').forEach(x=>x.remove());return d.outerHTML})()");open(f'/home/claude/img/{n}.html','w').write(h)
    await guarda('elec1');await pg.click('[data-act=conJug][data-v=no]');await guarda('elec2')
    await pg.set_viewport_size({'width':390,'height':780});await foto('elec-v');await pg.set_viewport_size({'width':844,'height':390})
    await pg.click('[data-act=miPais]');print(await ev("()=>[!!S.jug,Object.values(S.teams).every(t=>t.lv===t.base),S.miPais]"));await ev("()=>{for(let i=0;i<3;i++)jugarFecha();render()}");await foto('elec3')
    print(err);await b.close()
asyncio.run(main())
""")
