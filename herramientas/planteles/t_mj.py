# Dibujos de Mi jugador. python3 t_mj.py [ANCHOxALTO] pantalla pantalla ...   (necesita el servidor en el 8765)
import sys,re,base64,glob;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W=[a for a in sys.argv[1:] if re.fullmatch(r'\d+x\d+',a)];AN,AL=map(int,(W or ['844x390'])[0].split('x'));N=[a for a in sys.argv[1:] if a not in W]
DI='/home/claude/scripts/'
s=arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';render()}")
    await pg.set_viewport_size({'width':AN,'height':AL})
    for f in [DI+'mj_base.js']+[x for x in sorted(glob.glob(DI+'mj_*.js')) if not x.endswith(('mj_base.js','_vivo.js','mj_2d.js','mj_guion.js','mj_lienzo.js'))]: 
        try: await pg.evaluate('c=>__t(c)',open(f).read())
        except Exception as e: print('NO CARGO',f,str(e)[:400])
    await pg.add_style_tag(content=open(DI+'mipart.css').read()+''.join(open(x).read() for x in sorted(glob.glob(DI+'mj_*.css'))))
    open('/home/claude/img/kits.json','w').write(await pg.evaluate('JSON.stringify({K:mjJ.kits(),PC:mjJ.PC})'))
    B=lambda f:'data:image/webp;base64,'+base64.b64encode(open('/home/claude/master-futbol/'+f,'rb').read()).decode()
    for k in N or await pg.evaluate('Object.keys(__mj)'):
        await pg.evaluate('k=>mjPone(k)',k);await pg.wait_for_timeout(350);suf='' if AN==844 else f'-{AN}'
        await pg.screenshot(path=f'/home/claude/ref/mj-{k}{suf}.png')
        print(k,await pg.evaluate('''()=>{const o=[],W=innerWidth,H=innerHeight;for(const e of document.querySelectorAll('body *')){const c=getComputedStyle(e);if(c.visibility==='hidden'||e.closest('svg,defs,#panel,#velo')||e.matches('main,.btn,.pu,.nv,.tabs button,.seg button,em'))continue;const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;const q=(e.className+'').slice(0,20)+' '+(e.textContent||'').trim().slice(0,22);if(r.right>W+1||r.bottom>H+1||r.left<-1)o.push('fuera: '+q+' '+[r.left,r.top,r.right,r.bottom].map(Math.round));if([...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&(e.scrollWidth>e.clientWidth+1&&c.display!=='inline'||e.scrollHeight>e.clientHeight+6&&c.overflow!=='visible'))o.push('texto cortado: '+q);}return o.slice(0,12)}'''))
        if AN==844:
            t=await pg.content();t=re.sub(r'<script.*?</script>','',t,flags=re.S);t=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',t)
            open(f'/home/claude/img/n-mj-{k}.html','w').write(t.replace('url(estadio.webp)',f'url({B("estadio.webp")})').replace('url("estadio.webp")',f'url({B("estadio.webp")})'))
""",'URU','sudamerica')
exec(s)
