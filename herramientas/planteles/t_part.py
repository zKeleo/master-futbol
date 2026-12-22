import sys,re,base64,json;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';render()}")
    await pg.evaluate('c=>__t(c)',open('/home/claude/scripts/maqpart.js').read());css=open('/home/claude/scripts/maqpart.css').read();B=lambda f:'data:image/webp;base64,'+base64.b64encode(open('/home/claude/marca/'+f,'rb').read()).decode()
    await pg.add_style_tag(content=css)
    for k in ('previa','vivo','cambios','fin'):
        await pg.evaluate("k=>{document.querySelectorAll('.ptd').forEach(e=>e.remove());document.body.insertAdjacentHTML('beforeend',__mq[k])}",k);await pg.wait_for_timeout(350);await pg.screenshot(path=f'/home/claude/ref/v-m{k}.png')
        t=await pg.content();t=re.sub(r'<script.*?</script>','',t,flags=re.S);t=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',t);t=re.sub(r'<div id="app".*?(?=<div class="ptd)','',t,flags=re.S) if '<div id="app"' in t else t
        open(f'/home/claude/img/n-m{k}.html','w').write(t.replace('url(estadio.webp)',f'url({B("estadio.webp")})').replace('url(carga.webp)','none'))
""",'URU','sudamerica'))
