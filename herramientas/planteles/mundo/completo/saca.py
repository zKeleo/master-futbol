from base import *
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await pagina(b)
    await pg.goto(U);await pg.wait_for_selector('.in-bt')
    r=await pg.ev('''async()=>{const L=async n=>(await fetch(PAQUETES+n+'.json')).json(),M=await L('mundo'),ps=[];for(const k of M.une)ps.push(await L(k));
      const pk=pqUnir(M,ps),j=x=>JSON.parse(JSON.stringify(x));
      return JSON.stringify({pk,err:validarPack(pk),X:{KIT_T:[...KIT_T],COLR:j(COLR),PREVIAS,FRANJAS:[...FRANJAS],PU_URU,PU_COR,SEL_COL,SEL_KIT,SEL_RAYAS:[...SEL_RAYAS],SEL_CONF,SL_NV,CI_ANF,CI_CUPO,CI_CC,NOM_TIT,CU_COL,TALENTO,CONT_CLUB,NACION,NOM_PAIS,CLASICOS0,PACK_BASE,LUGARES,CAN_L}})}''')
    print(pg.err);open('crudo.json','w').write(r);await b.close()
with Srv(): asyncio.run(main())
r=json.load(open('crudo.json'));print(r['err'],{k:len(v) for k,v in r['X'].items()},{k:(len(v) if hasattr(v,'__len__') else v) for k,v in r['pk'].items()})
