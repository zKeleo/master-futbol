# Maquetas con personajes + las pantallas que ya existen con las caras nuevas. python3 t_maqper.py ANCHOxALTO [club]
import sys,re,base64;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in sys.argv[1].split('x'));CL=sys.argv[2] if len(sys.argv)>2 else 'Danubio';R='/home/claude/scripts/';G='/home/claude/master-futbol/'
im=lambda f:'data:image/webp;base64,'+base64.b64encode(open(G+f,'rb').read()).decode()
async def c(pg,ev,foto):
    async def hoja(n):
        await foto('m-'+n);s=await pg.content();s=re.sub(r'<script.*?</script>','',s,flags=re.S);s=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',s);s=re.sub(r'<div id="carga".*?</div></div>','',s,flags=re.S)
        s=s.replace('src="nombre.webp"','src="'+im('nombre.webp')+'"').replace('url(estadio.webp)','url('+im('estadio.webp')+')').replace('url(carga.webp)','none');s=re.sub(r'(href|src)="(per/[a-z0-9]+\.webp)"',lambda m:m.group(1)+'="'+im(m.group(2))+'"',s)
        open(f'/home/claude/img/m-{n}-{W}.html','w').write(s)
    await ev("()=>{S.mjN.c=2;render()}");await hoja('crear')
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();const t=Object.keys(S.teams).find(t=>S.teams[t].n==='%s');const of=S.mjN.of[0];of.t=t;mjArranca(of);S.mj.tec=80;ui.tab='mcSem';render()}"%CL);await hoja('semana')
    await ev("()=>{ui.tab='mjCar';render()}");await hoja('carrera')
    await ev("()=>{S.jug[S.mc.club]=S.jug[S.mc.club].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.hasta=2029;S.mc.plata=6e6;S.mc.dt={n:'Jorge Fossati',c:1,cv:1,p:'URU',e:58,y:S.year,o:'futbolista',es:'parejo'};S.mc.pide=mcPide(S.mc.club);canIni();mcMejores();for(let i=0;i<9;i++)jugarFecha();ui.rev=null;ui.tab='mcClub';ui.ecV='car';render()}");await hoja('dt')
    await pg.add_style_tag(content=open(R+'maq_per.css').read());js=open(R+'maq_per.js').read()
    for n,f in (('prueba','mqPrueba'),('debut','mqDebut'),('decision','mqDecision')):
        await pg.evaluate("q=>__t(q)","(()=>{"+js+";ui.tab='mcSem';render();document.querySelector('#top').innerHTML='';document.querySelector('#tabs').innerHTML='';document.querySelector('#vista').innerHTML="+f+"();scrollTo(0,0)})()");await pg.wait_for_timeout(250);await hoja(n)
if __name__=='__main__': corre(c,W,H)
