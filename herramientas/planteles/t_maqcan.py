# Maquetas de cantera y convocados. python3 t_maqcan.py ANCHOxALTO
import sys,re,base64;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in sys.argv[1].split('x'));R='/home/claude/scripts/'
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();mjArranca(S.mjN.of.find(t=>/Wanderers/.test(nombre(t)))||S.mjN.of[0]);S.jug[S.mc.club]=S.jug[S.mc.club].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.hasta=2029;S.mc.plata=6e6;canIni();canSubir(S.mc.can.sort((a,b)=>b.j[5]-a.j[5])[0]);S.mc.can.push(canNace(),canNace());mcMejores();for(let i=0;i<9;i++)jugarFecha();ui.rev=null;render()}")
    await pg.add_style_tag(content=open(R+'maq_can2.css').read())
    js=open(R+'maq_can2.js').read()
    im=lambda f:'data:image/webp;base64,'+base64.b64encode(open('/home/claude/master-futbol/'+f,'rb').read()).decode()
    for n,t,f in (('reserva','mcCan','mqReserva'),('convocados','mcEq','mqConv')):
        await pg.evaluate("q=>__t(q)","(()=>{"+js+";ui.canT=null;ui.tab='"+t+"';render();document.querySelector('#vista').innerHTML="+f+"();scrollTo(0,0)})()")
        await foto('m-'+n);print(n,await ev("()=>[document.documentElement.scrollHeight,innerHeight,document.documentElement.scrollWidth]"))
        s=await pg.content();s=re.sub(r'<script.*?</script>','',s,flags=re.S);s=re.sub(r'<link[^>]*(preload|manifest|icon)[^>]*>','',s);s=re.sub(r'<div id="carga".*?</div></div>','',s,flags=re.S)
        s=s.replace('src="nombre.webp"','src="'+im('nombre.webp')+'"').replace('url(estadio.webp)','url('+im('estadio.webp')+')').replace('url(carga.webp)','none')
        open(f'/home/claude/img/m-{n}-{W}.html','w').write(s)
corre(c,W,H)
