# el penal en medio del partido, en Mi jugador: python3 t_pemj.py pat|arq
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
K=sys.argv[1] if len(sys.argv)>1 else 'pat'
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:%d,nu:%d,c:3});mjPrimeras();mjArranca(S.mjN.of[0]);for(const q in S.mj.q)S.mj.q[q]=90;S.mj.te=95;mjPone();for(let i=0;i<30;i++){S.mc.les={};S.mj.le=null;S.mc.en={};if(!pvAbrir()){jugarFecha();ui.rev=null;continue;}if(pvA().mj.ti)break;pvSolo(pvA());pvCierra();ui.rev=null;}PE_GOL=1;PE_AT=.7;PE_TI=.6;S.mj.q.rem=99;render()}"%((9,9) if K=='pat' else (0,1)))
    await pg.click('[data-act=pvIr]');v=set();n=0;cerro=0;d=0
    for i in range(1300):
        await pg.wait_for_timeout(50)
        s=await ev("()=>{const p=pvA();if(!p)return null;if(p.mj.jg){pvCon(()=>mjAplica(p,mjRes(p.mj.jg.J,0,true,.5)));p.mj.jg=null;render();return{};}if(p.pa){p.pa=0;p.ent=0;render()}const X=PE_X&&PE_X.x;return{pe:!!PE_X,fa:X&&X.fa,yo:p.pe&&p.pe.yo,ps:X&&X.ps,d:X&&X.d,que:p.pe&&p.pe.que,t:X&&X.t,m:p.min}}")
        if s is None: break
        if s.get('fa'):
            if not cerro and n==0:
                cerro=1;a=await ev("()=>JSON.stringify(pvA().pe)");await pg.reload();await pg.wait_for_timeout(1500);await pg.click('[data-act=seguir]');await pg.wait_for_timeout(1500);print('cerré y volví:',a==await ev("()=>JSON.stringify(pvA().pe)"),await ev("()=>!!PE_X"));await ev("()=>{PE_GOL=1;PE_AT=.7;PE_TI=.6}");continue
            if K=='pat' and s['t']>.5 or s['ps']:
                if n==0: await foto('pe-'+K,False)
                await pg.click('.tn-z button >> nth=%d'%([0,3,5][n%3] if K=='pat' else await ev("()=>{const b=document.querySelector('.tn-z .pis');return b?[...b.parentNode.children].indexOf(b):1}")));n+=1
        elif s.get('d') and s.get('yo') and s['que'] not in v: v.add(s['que']);await pg.wait_for_timeout(300);await foto('pe-'+K+'-'+s['que'],False)
    print(n,v,await ev("()=>ui.pvf&&[ui.pvf.gm,ui.pvf.gr,JSON.stringify(ui.pvf.mj.j)]"));await foto('pe-fin-'+K)
corre(c,844,390,'sudamerica')
