# quién grita según la cancha y qué hace la tribuna: gol tuyo, gol de ellos y "uh", de local, de visitante y en neutral. python3 t_son_cancha.py
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
async def c(pg,ev,foto):
    await ev("()=>{window.__l=[];const v=son;son=(n,q)=>{if(n)__l.push(n);return v(n,q)};}")
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]');await pg.click('[data-act=jugar]');await pg.click('[data-act=pvIr]');await ev("()=>{mjMin=()=>'';}")
    await pg.wait_for_timeout(2500);t=lambda:ev("()=>+(sonF.g.gain.value/SON_V.tribuna).toFixed(2)")
    for n,l,k in(('local',True,0),('visitante',False,0),('neutral',False,1)):
        for q in('gol','contra'):
            await ev("()=>{const p=pvA();p.loc=%s;p.n=%d;__l.length=0;sonPasa('%s')}"%(str(l).lower(),k,q));o=[]
            for i in range(6):await pg.wait_for_timeout(900);o.append(await t())
            if q=='gol' and l:
                await ev("()=>{sonPasa('gol');sonF.n=1.25;sonVa();sonOla(1.3,1);sonF.n=1;sonVa()}");await pg.wait_for_timeout(700);print('  cambia de pantalla en pleno grito, tribuna en',await t());await pg.wait_for_timeout(4500);await ev("()=>{__l.length=1}")
            print(n,q,'suena:',await ev("()=>__l.join()") or 'nada','| tribuna',o)
        print(n,'uh tuyo / de ellos:',await ev("()=>{__l.length=0;sonU=-1e5;sonPasa('uh',{riv:0});const a=__l.join()||'nada';__l.length=0;sonU=-1e5;sonPasa('uh',{riv:1});return a+' / '+(__l.join()||'nada')}"))
        await pg.wait_for_timeout(2500)
corre(c)
