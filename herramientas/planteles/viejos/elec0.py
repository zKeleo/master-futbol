exec(open('/home/claude/scripts/v17.py').read().split("    R=await ev(")[0].replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").split("    await pg.click('.pais[data-v=URU]")[0]+"""
    await pg.click('.pais[data-v=URU]');await foto('elige');print(await pg.evaluate("document.querySelector('.elige').outerHTML.slice(0,2500)"));print(await pg.evaluate("document.querySelector('.elige').outerHTML.slice(-1500)"));await b.close()
asyncio.run(main())
""")
