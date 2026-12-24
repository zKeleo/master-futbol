# Penales que se juegan en Mi jugador: python3 t_tanj.py [pat|arq] [ANCHOxALTO] [saltear]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
K=sys.argv[1] if len(sys.argv)>1 else 'pat';W,H=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '844x390').split('x'));SA=len(sys.argv)>3
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:%d,nu:%d,c:3});mjPrimeras();mjArranca(S.mjN.of[0]);for(const q in S.mj.q)S.mj.q[q]=70;S.mj.te=95;mjPone();render()}"%((9,9) if K=='pat' else (0,1)))
    r=await ev("""()=>{for(let i=0;i<220;i++){if(S.se.fin){ui.rev=null;S.mj.of=[];nuevaTemporada();}S.mc.les={};S.mj.le=null;S.mc.en={};if(S.mj.sl)slSimula();S.mj.ver=null;if(!pvAbrir()){jugarFecha();ui.rev=null;continue;}
      const p=pvA(),x=pvLlave(p);if(!p.mj.no&&x&&!x.t.w&&(x.n!==2||x.t.legs[0])&&p.on.includes(p.mj.k)){render();return[p.c,x.n,i,JSON.stringify(x.t.legs)];}pvSolo(p);pvCierra();ui.rev=null;}return 'nada'}""");print(r)
    print(await ev("""()=>{const p=pvA();pvSolo(p);const x=pvLlave(p),l=x.t.legs[0];p.go=[];p.les=[];p.ro=[];p.vac=[];if(!p.on.includes(p.mj.k))p.on[p.on.length-1]=p.mj.k;p.gm=p.gr=1;if(x.n===2){const q=x.t.a===S.mc.club?l:[l[1],l[0]];p.gm=1+Math.max(0,q[1]-q[0]);p.gr=1+Math.max(0,q[0]-q[1]);}pvTermina();render();return[pvVaPen(p),!!p.tj,JSON.stringify(p.tj)]}"""))
    n=0;h=set();cerro=0
    for i in range(700):
        await pg.wait_for_timeout(70)
        s=await ev("()=>{const X=TN_EL&&TN_EL.x;return X?[X.i,X.fa,X.f,X.t,X.ps,X.d,X.T[X.i]&&X.T[X.i].tk]:null}")
        if not s: continue
        if s[2]: break
        if s[1]=='pat' and s[3]>.4:
            if 'pat' not in h: h.add('pat');await foto('tj-pat',False)
            if SA: await pg.click('.pt-cab [data-act=pvTn]');break
            await pg.click('.tn-z button >> nth=%d'%[0,3,5][n%3]);n+=1;await pg.wait_for_timeout(200)
            if n==1: await foto('tj-pat2',False)
        elif s[1]=='arq':
            if s[4]:
                if 'arq' not in h: h.add('arq');await foto('tj-arq',False)
                l=await ev("()=>{const b=document.querySelector('.tn-z .pis');return b?[...b.parentNode.children].indexOf(b):1}")
                try: await pg.click(f'.tn-z button >> nth={l}',timeout=400);n+=1
                except Exception as e: print('no llegó',s)
        elif s[5]:
            d=await ev("()=>{const x=TN_EL.x.T[TN_EL.x.i];return x.yo?x.yo+x.que:''}")
            if d and d not in h: h.add(d);await pg.wait_for_timeout(300);await foto('tj-'+d,False)
            if not cerro and s[0]>=2: # cerrar el juego en el medio: sigue donde estaba
                cerro=1;a=await ev("()=>[JSON.stringify(pvA().tj.L),pvA().tj.x]");await pg.reload();await pg.wait_for_timeout(1500);await pg.click('[data-act=seguir]');await pg.wait_for_timeout(1500);print('cerré y volví:',a,await ev("()=>[JSON.stringify(pvA().tj.L),pvA().tj.x,!!TN_EL]"));continue
            await pg.click('#tnj canvas',position={'x':W*.12,'y':H*.8})
    await pg.wait_for_timeout(900);await foto('tj-fin',False);print(h,n,await ev("()=>{const p=ui.pvf;return p&&[JSON.stringify(p.tp),JSON.stringify(p.tn),JSON.stringify(pvTanda(p)),pvCopa(p),JSON.stringify(p.mj.j.slice(-1)),JSON.stringify(p.tj.L)]}"))
    if await pg.query_selector('#tnj .pr-sig'): await pg.click('#tnj .pr-sig')
    await foto('tj-final');await pg.click('[data-act=pvSeg]');await pg.wait_for_timeout(300);await foto('tj-sigue')
corre(c,W,H,'sudamerica')
