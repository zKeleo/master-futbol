import sys,re,base64;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();ui.rev=null;ui.tab='inicio';render()}")
    nb='data:image/webp;base64,'+base64.b64encode(open('/home/claude/marca/nombre.webp','rb').read()).decode()
    for w,h,n in [(844,390,'n-i1'),(1180,820,'n-i2'),(667,331,'n-i3')]:
        await pg.set_viewport_size({'width':w,'height':h});await pg.wait_for_timeout(300)
        t=await pg.content();t=re.sub(r'<script.*?</script>','',t,flags=re.S);t=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',t);t=t.replace('src="nombre.webp"',f'src="{nb}"')
        print(n,len(t),re.findall(r'<img[^>]*src="([^"]{0,60})',t),'carga' if 'id="carga"' in t else '')
        open(f'/home/claude/img/{n}.html','w').write(t)
""",'URU','sudamerica'))
