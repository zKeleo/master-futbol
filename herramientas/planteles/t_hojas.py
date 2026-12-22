# guarda cada pantalla como página suelta para el lienzo
import sys,re,base64;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();ui.rev=null}")
    B=lambda f:'data:image/webp;base64,'+base64.b64encode(open('/home/claude/marca/'+f,'rb').read()).decode()
    async def hoja(n,js):
        await ev("()=>{"+js+";render();scrollTo(0,0)}");await pg.wait_for_timeout(350)
        t=await pg.content();t=re.sub(r'<script.*?</script>','',t,flags=re.S);t=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',t);t=re.sub(r'<div id="carga".*?</div></div>','',t,flags=re.S)
        open(f'/home/claude/img/{n}.html','w').write(t.replace('src="nombre.webp"',f'src="{B("nombre.webp")}"').replace('url(estadio.webp)',f'url({B("estadio.webp")})').replace('url(carga.webp)','none'))
    for k,t in [('sem','mcSem'),('eq','mcEq'),('merc','mcMerc'),('tab','ligas'),('can','mcCan'),('club','mcClub')]: await hoja('n-e-'+k,f"ui.tab='{t}'")
    await pg.click('[data-act=ecVer][data-v=ins]');await hoja('n-e-ins','0')
    await hoja('n-i844',"ui.tab='inicio'");await hoja('n-inm','ui.nm=true');await hoja('n-e-tienda',"ui.nm=false;ui.ti='tienda'");await hoja('n-ipa',"ui.ti=null;ui.partidas=true;PT.l=PT.l.filter(p=>p.mc)")
    await hoja('n-perfil',"ui.partidas=false;Object.assign(PF,{n:'Keleo',sim:26,mc:12,pj:520,g:287,ti:5,lg:['uno','asc','t10','g100','reto']});ui.pf='perfil'");await hoja('n-config',"ui.pf='conf'");await ev('()=>{ui.pf=null;render()}')
    await pg.set_viewport_size({'width':1180,'height':820});await hoja('n-i1180',"ui.partidas=false;ui.tab='inicio'");await hoja('n-et-sem',"ui.tab='mcSem'");await hoja('n-et-merc',"ui.tab='mcMerc'")
    await pg.screenshot(path='/home/claude/ref/v-tmerc.png');await ev("()=>{ui.tab='mcEq';render()}");await pg.wait_for_timeout(300);await pg.screenshot(path='/home/claude/ref/v-teq.png')
    await pg.set_viewport_size({'width':667,'height':331})
    for k,t in [('sem','mcSem'),('eq','mcEq'),('merc','mcMerc'),('tab','ligas')]:
        await ev("()=>{ui.tab='"+t+"';render();scrollTo(0,0)}");await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/ref/v-c{k}.png');print(k,await pg.evaluate('document.documentElement.scrollWidth'))
""",'URU','sudamerica'))
