import sys,re,base64;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    B=lambda f:'data:image/webp;base64,'+base64.b64encode(open('/home/claude/marca/'+f,'rb').read()).decode()
    async def saca(n,W=844,H=390):
        await ev("()=>{document.querySelectorAll('#top,#tabs').forEach(e=>e.style.display='none');const v=document.getElementById('vista'),c=document.querySelector('.cuadro');for(const e of [...v.children])if(!e.contains(c)&&e!==c.previousElementSibling)e.style.display='none';const g=[...document.querySelectorAll('#vista h2')].filter(h=>!/Eliminatorias/.test(h.textContent));g.forEach(h=>h.style.display='none');v.style.paddingTop='10px';scrollTo(0,0)}")
        await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/ref/v-{n}.png')
        t=await pg.content();t=re.sub(r'<script.*?</script>','',t,flags=re.S);t=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',t)
        open(f'/home/claude/img/n-{n}.html','w').write(t.replace('url(estadio.webp)',f'url({B("estadio.webp")})').replace('url(carga.webp)','none'))
        await ev("()=>{document.querySelectorAll('#top,#tabs').forEach(e=>e.style.display='');render()}")
    MIO="S.mc.club=Object.values(S.teams).filter(t=>t.n==='Peñarol')[0].id;S.mc.on=[];mcMejores();"
    await ev("()=>{S.config.ritmo='todos';"+MIO+"const c=()=>S.se.copas.libertadores;let y=0;for(;;){while(!S.se.fin&&!(c().ko.filter(Boolean).length>=2&&c().ko[1].ties.every(t=>t.legs.length>0)))jugarFecha();const t=S.mc.club;if(!S.se.fin&&c().ko[1].ties.some(x=>x.a===t||x.b===t)||y++>12)break;while(!S.se.fin)jugarFecha();S.mc.fuera=false;S.mc.hasta=S.year+3;S.mc.ofs=[];nuevaTemporada();}ui.rev=null;ui.tab='copas';ui.copa='libertadores';render()}");await saca('ll-medio')
    await ev("()=>{while(!S.se.fin)jugarFecha();ui.rev=null;ui.tab='copas';ui.copa='libertadores';render()}");await saca('ll-fin')
    await ev("()=>{ui.copa='copa-arg';ui.ll={c:'ccopa-arg',v:0,s:null};render()}");await saca('ll-lista')
""",'URU','sudamerica'))
