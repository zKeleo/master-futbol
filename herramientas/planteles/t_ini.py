import sys,re,base64;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();ui.rev=null;ui.tab='inicio';render()}")
    nb='data:image/webp;base64,'+base64.b64encode(open('/home/claude/marca/nombre.webp','rb').read()).decode()
    async def hoja(n):
        t=await pg.content();t=re.sub(r'<script.*?</script>','',t,flags=re.S);t=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',t);open(f'/home/claude/img/{n}.html','w').write(t.replace('src="nombre.webp"',f'src="{nb}"'))
    for w,h in [(844,390),(667,331),(740,340),(932,430),(1180,820)]:
        await pg.set_viewport_size({'width':w,'height':h});await foto(f'i{w}')
        if w in(844,1180):await hoja(f'n-i{w}')
    await pg.set_viewport_size({'width':844,'height':390});await pg.click('[data-act=partidas]');await foto('ipa')
    await pg.click('.pa-c:not(.act) [data-act=paAbrir]');await pg.wait_for_timeout(1200);print('abrí la otra',await ev('()=>[!!S.mc,ui.tab]'));await ev("()=>{ui.tab='inicio';render()}");await foto('isim');await pg.click('[data-act=partidas]');await pg.click('.pa-c:not(.act) [data-act=paAbrir]');await pg.wait_for_timeout(1200);await ev("()=>{ui.tab='inicio';render()}");await pg.click('[data-act=partidas]');await ev("()=>{PT.l=PT.l.filter(p=>p.mc);render()}");await foto('ipa1');await hoja('n-ipa');await pg.click('[data-act=paNueva]');await foto('inm');await hoja('n-inm')
    await pg.set_viewport_size({'width':667,'height':331});await foto('inm6');await pg.set_viewport_size({'width':844,'height':390})
    print('sigue la mía',await ev('()=>[!!S.mc,S.se.fecha,S.gid]'))
    await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector('.bv-pk');await foto('ibv');await pg.click('[data-act=bvModo]');await pg.click('[data-act=nmVolver]');await pg.click('[data-act=paVolver]');await foto('icont')
    await pg.click('[data-act=seguir]');await pg.wait_for_timeout(1200);print('volvió',await ev('()=>[!!S.mc,S.se.fecha,S.gid,ui.tab,!!S.sinElegir]'));await foto('ivol')
    await ev("()=>{ui.tab='inicio';render()}");await pg.click('[data-act=tiAbrir]');await foto('iti')
""",'URU','sudamerica').replace("await nueva('sim');","await pg.wait_for_timeout(1500);await foto('i0');await nueva('sim');"))
