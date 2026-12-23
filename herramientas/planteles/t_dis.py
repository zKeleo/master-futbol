# dibujo (sin activar): las piezas de arriba del partido y el festejo del gol
import sys,re,base64;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
CSS=open('/home/claude/scripts/midis.css').read()
exec(arma("""    B=lambda f:'data:image/webp;base64,'+base64.b64encode(open('/home/claude/marca/'+f,'rb').read()).decode()
    await pg.add_style_tag(content=CSS)
    async def saca(n):
        await pg.wait_for_timeout(500);await pg.screenshot(path=f'/home/claude/ref/v-{n}.png')
        t=await pg.content();t=re.sub(r'<script.*?</script>','',t,flags=re.S);t=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',t);open(f'/home/claude/img/n-{n}.html','w').write(t.replace('url(estadio.webp)',f'url({B("estadio.webp")})').replace('url(carga.webp)','none'))
    PZ='''()=>{const p=pvA()||ui.pvf,s=document.querySelector('.pt-cab>span'),l=document.querySelector('.pt-cab .lk');if(s)s.outerHTML=`<span class="pz"><b>${S.se.ligas[p.c]?'Fecha '+p.f:esc(nomComp(p.c).replace(/^Copa (de la |de |del )?/,''))}</b><i>${p.n?'Neutral':p.loc?'Local':'Visitante'}</i></span>`;if(l){const fin=l.dataset.act==='pvFin';l.className='pzb';l.innerHTML=(fin?'Ir al final':'Solo el resultado')+ICO(fin?'<path d="M5 6l7 6-7 6zM13 6l7 6-7 6z"/>':'<path d="M6 5l10 7-10 7zM19 5v14"/>',16);}}'''
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');S.mc.fuera=false;S.mc.club=Object.values(S.teams).find(t=>t.n==='Peñarol').id;S.mc.on=[];mcMejores();for(let i=0;i<13;i++)jugarFecha();let n=0;while(n++<9&&mcProx()[0].loc)jugarFecha();mcMejores();ui.rev=null;AJ.mudo=1;pvAbrir();render()}");await ev(PZ);await saca('pz-previa')
    await ev("()=>{const p=pvA();p.st='viv';p.pa=1;pvCon(()=>{while(p.min<63)pvMin(p,true)});p.st='viv';render()}");await ev(PZ);await saca('pz-vivo')
    GOL='''(mio)=>{const p=pvA(),t=mio?S.mc.club:p.r,[a,b]=colores(S.teams[t]),j=mio?mcJ(p.on[9]):p.ri.on[9].j;document.querySelectorAll('.fg').forEach(e=>e.remove());document.querySelector('.ptd').insertAdjacentHTML('beforeend',`<div class="fg${mio?'':' c'}" style="--c1:${a};--c2:${b}"><div class="fg-b"><i class="fj1"></i><i class="fj2"></i><div class="fg-j">${camiseta(t,j[1]||'',false,mio?92:64)}</div><div class="fg-t"><strong>${mio?'¡GOOOL!':'Gol de '+esc(nombre(t))}</strong><p><b>${esc(j[0])}</b><span>${mTx(63)}</span></p></div><div class="fg-r num">${dot(p.h)}<b>${mio?(p.loc?'2 - 1':'1 - 2'):(p.loc?'1 - 1':'1 - 1')}</b>${dot(p.a)}</div></div></div>`)}'''
    await pg.evaluate("a=>__t(a)",'('+GOL+')(true)');await saca('pz-gol');await pg.evaluate("a=>__t(a)",'('+GOL+')(false)');await saca('pz-contra')
""",'URU','sudamerica'))
