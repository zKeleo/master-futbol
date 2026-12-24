# Penales que se juegan en Mi jugador: python3 t_tanj.py [pat|arq] [ANCHOxALTO] [saltear]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
K=sys.argv[1] if len(sys.argv)>1 else 'pat';W,H=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '844x390').split('x'));SA=len(sys.argv)>3
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:%d,nu:%d,c:3});mjPrimeras();mjArranca(S.mjN.of[0]);for(const q in S.mj.q)S.mj.q[q]=70;S.mj.te=95;mjPone();render()}"%((9,9) if K=='pat' else (0,1)))
    r=await ev("""()=>{for(let i=0;i<220;i++){if(S.se.fin){ui.rev=null;S.mj.of=[];nuevaTemporada();}S.mc.les={};S.mj.le=null;S.mc.en={};if(S.mj.sl)slSimula();S.mj.ver=null;if(!pvAbrir()){jugarFecha();ui.rev=null;continue;}
      const p=pvA(),x=pvLlave(p);if(!p.mj.no&&x&&!x.t.w&&(x.n!==2||x.t.legs[0])&&p.on.includes(p.mj.k)){render();return[p.c,x.n,i,JSON.stringify(x.t.legs)];}pvSolo(p);pvCierra();ui.rev=null;}return 'nada'}""");print(r)
    print(await ev("""()=>{const p=pvA();pvSolo(p);const x=pvLlave(p),l=x.t.legs[0];p.go=[];p.les=[];p.ro=[];p.vac=[];if(!p.on.includes(p.mj.k))p.on[p.on.length-1]=p.mj.k;p.gm=p.gr=1;if(x.n===2){const q=x.t.a===S.mc.club?l:[l[1],l[0]];p.gm=1+Math.max(0,q[1]-q[0]);p.gr=1+Math.max(0,q[0]-q[1]);}pvTermina();render();return[pvVaPen(p),!!p.tj,JSON.stringify(p.tj)]}"""))
    import os,shutil
    D='/tmp/fj-'+K;shutil.rmtree(D,True);os.makedirs(D)
    await ev("()=>{window.__q=[];window.__c=0;window.requestAnimationFrame=f=>{__q.push(f);return 1};window.__p=()=>{__c+=20;const q=__q;__q=[];q.forEach(f=>f(__c));}}")
    await ev("()=>{render()}");await pg.wait_for_selector('.tn-q b');n=0;x=0;es=0;v=0
    while n<1500 and x<45:
        await ev("()=>{__p();__p()}");await pg.screenshot(path=f'{D}/{n:04d}.jpg',type='jpeg',quality=88);n+=1
        s=await ev("()=>{const X=TN_EL&&TN_EL.x;return X?[X.i,X.fa,X.f,X.ps]:null}")
        if s and s[1]:
            es+=1
            if s[1]=='pat' and es>45: await pg.click('.tn-z button >> nth=%d'%[2,3,5][v%3]);v+=1;es=0
            elif s[1]=='arq' and s[3]:
                if es>=0: es=-999
                if es>-988: l=await ev("()=>{const b=document.querySelector('.tn-z .pis');return b?[...b.parentNode.children].indexOf(b):1}");await pg.click(f'.tn-z button >> nth={l}');es=0;v+=1
        else: es=0
        if s and s[2]: x+=1
    print('cuadros',n)
corre(c,W,H,'sudamerica')
