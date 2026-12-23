import asyncio
exec(open('/home/claude/scripts/cr.py').read().split('FUZZ=')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for dev,w,h in [('tel',844,390),('tab',1180,820)]:
      pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=1.5); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
      await pg.add_init_script("let _s=11;Math.random=()=>{_s=(_s*16807)%2147483647;return _s/2147483647}")
      await pg.route('**/paquetes.json',lambda r:r.abort()); pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
      async def foto(n):
        await pg.wait_for_timeout(250); await pg.screenshot(path=f'/home/claude/img/{dev}-{n}.png'); open(f'/home/claude/img/{dev}-{n}.html','w').write(await pg.evaluate(SNAP))
      await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_selector('.bv'); await foto('cr0'); await pg.click('[data-act=bvSin]'); await foto('cr1')
      await pg.click('.btn[data-act=crMas]'); await foto('cr2')
      await pg.fill('.cr-nom','Liga del barrio'); await pg.press('.cr-nom','Enter'); await pg.locator('.cr-nom').blur()
      await pg.fill('.cr-n input','12'); await pg.locator('.cr-n input').blur(); await pg.click('[data-act=emModelo][data-v=dos]'); await foto('cr3')
      await pg.click('[data-act=crTab][data-v=clubes]'); await foto('cr4')
      await pg.click('[data-act=crPegar]'); await pg.fill('#crTxt','\n'.join(['Los Pibes','La Banda del Fondo','Real Asado','Tercer Tiempo','Atlético Siesta','Los Galácticos','Deportivo Lunes','Mate Amargo','Punta y Taco','El Rejunte','Sin Aire FC','Los Suplentes'])); await pg.click('[data-act=crPegarOk]'); await foto('cr5')
      await pg.click('[data-act=crTab][data-v=reglas]'); await pg.select_option('[data-ch=crB]','__nueva'); await foto('cr6')
      await pg.click('.btn[data-act=crListo]'); await pg.click('.btn[data-act=crMas]'); await pg.fill('.cr-nom','Mundialito'); await pg.locator('.cr-nom').blur(); await pg.fill('.cr-n input','24'); await pg.locator('.cr-n input').blur(); await pg.click('[data-act=emModelo][data-v=grupos]'); await foto('cr7')
      await pg.click('[data-act=crMedida]'); await foto('cr8')
      await pg.click('.btn[data-act=crListo]'); await pg.click('[data-act=crMasCopa]'); await foto('cr9'); await pg.click('.btn[data-act=crListo]'); await foto('cr10')
      await pg.click('[data-act=crEmpezar]'); await foto('cr11')
      await pg.click('[data-act=jugar]'); await pg.wait_for_timeout(1500); await foto('cr12')
      print(dev,err); await pg.close()
    await b.close()
asyncio.run(main())
