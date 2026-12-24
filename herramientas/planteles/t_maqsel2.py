# Maquetas de la prensa, las eliminatorias y el Mundial. python3 t_maqsel2.py ANCHOxALTO [club]
import sys,re,base64;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in sys.argv[1].split('x'));CL=sys.argv[2] if len(sys.argv)>2 else 'Danubio';R='/home/claude/scripts/';G='/home/claude/master-futbol/'
im=lambda f:'data:image/webp;base64,'+base64.b64encode(open(G+f,'rb').read()).decode()
async def c(pg,ev,foto):
    async def hoja(n):
        await foto('m-'+n);s=await pg.content();s=re.sub(r'<script.*?</script>','',s,flags=re.S);s=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',s);s=re.sub(r'<div id="carga".*?</div></div>','',s,flags=re.S)
        s=s.replace('src="nombre.webp"','src="'+im('nombre.webp')+'"').replace('url(estadio.webp)','url('+im('estadio.webp')+')').replace('url(carga.webp)','none');s=s.replace('url(per/banderas.webp)','url('+im('per/banderas.webp')+')');s=re.sub(r'(href|src)="(per/[a-z0-9]+\.webp)"',lambda m:m.group(1)+'="'+im(m.group(2))+'"',s)
        open(f'/home/claude/img/m-{n}-{W}.html','w').write(s)
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();const t=Object.keys(S.teams).find(t=>S.teams[t].n==='%s');const of=S.mjN.of[0];of.t=t;mjArranca(of);ui.tab='mcSem';render()}"%CL)
    await pg.add_style_tag(content=open(R+'maq_per.css').read()+open(R+'maq_sel2.css').read());js=open(R+'miban.js').read()+open(R+'maq_sel2.js').read()
    for n,f in (('prensa','mqPrensa'),('elim','mqElim'),('grupos','mqGrupos'),('llaves','mqLlaves')):
        await pg.evaluate("q=>__t(q)","(()=>{"+js+";ui.tab='mcSem';render();document.querySelector('#top').innerHTML='';document.querySelector('#tabs').innerHTML='';document.querySelector('#vista').innerHTML="+f+"();scrollTo(0,0)})()");await pg.wait_for_timeout(250);await hoja(n)
if __name__=='__main__': corre(c,W,H)
