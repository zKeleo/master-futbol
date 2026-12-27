from base import *
exec(open(M+'pru/fotos.py').read().split('async def main')[0].split('from base import *')[1])
async def main(b):
    # la jugada dibujada y la tanda, con el rival de suplente
    pg=await pagina(b);await pg.ev(ENTRA,[D,'mc'])
    print(await pg.ev("""async()=>{await mjCarga();const t=S.mc.club,r=Object.keys(S.teams).find(x=>S.teams[x].n==='Nube Alta');S.mc.pv=pvNuevo(ligas()[0].id,t,r,0);const p=S.mc.pv;p.st='fin';p.gm=p.gr=1;p.tn={pen:[4,3],se:0,sem:5,ok:0};ui.pvf=p;ui.tab='mcSem';render();return mjHay();}"""));await pg.wait_for_timeout(2500);await foto(pg,'mc-tanda');await pg.wait_for_timeout(1500);await foto(pg,'mc-tanda2');await pg.context.close()
    pg=await pagina(b);await pg.ev(ENTRA,[D,'mj'])
    print(await pg.ev("""async()=>{await mjCarga();const me=S.mc.club,ot=Object.keys(S.teams).filter(x=>x!==me&&S.jug[x]);let r=ot.find(x=>S.teams[x].k2);if(S.teams[me].k2)r=ot.find(x=>S.teams[x].n==='Nube Alta')||ot[0];S.teams[me].c1='#12305e';S.teams[me].k='l';S.mc.pv=pvNuevo(ligas()[0].id,me,r,0);ui.pvf=null;ui.tab='mcSem';const p=S.mc.pv;p.st='viv';p.min=12;p.pa=1;p.mj.k=p.mj.k||mjK();p.mj.jg={J:mjArma(p)};render();return[nombre(me),nombre(r),mjDatos(p).riv.kit.a,mjDatos(p).mio.kit.a];}"""));await pg.wait_for_timeout(2500);await foto(pg,'mj-jugada');await pg.context.close()
corre(main)
