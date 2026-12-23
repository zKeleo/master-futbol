import asyncio
exec(open('/home/claude/scripts/v17.py').read().split("    R=await ev(")[0].replace("async def main():","async def main(pack,pais):").replace("data-v=mundo","data-v='+pack+'").replace("data-v=URU","data-v='+pais+'")+"""
    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<20;i++)jugarFecha();ui.tab='copas';ui.cajaCopa=true;render()}");await foto('p-'+pack)
    print(pack,await pg.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('.desp').length]"),await ev("()=>{const L=ligas().find(l=>l.p===S.miPais);return portalFecha(L.id).map(x=>x.titulo+' / '+x.texto)}"),err);await b.close()
asyncio.run(main('sudamerica','ARG'));asyncio.run(main('europa','ENG'))
""")
