# La tanda de penales: busca un cruce de copa de tu club, lo fuerza a empate, lo saltea y mira la tanda, el final y las llaves
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));P=f'/tmp/tn{W}-'
exec(arma("""    import os,shutil;shutil.rmtree("/tmp/fil",True);os.makedirs("/tmp/fil")
    await pg.set_viewport_size({'width':W,'height':H})
    async def f(n): await pg.wait_for_timeout(120);await pg.screenshot(path=P+n+'.png')
    r=await ev(r'''()=>{localStorage.setItem('master-futbol.prueba','1');
      const t=S.mc.club;for(let i=0;i<150;i++){if(S.se.fin){return 'fin'}
        if(!pvAbrir()){jugarFecha();continue;}const p=pvA(),c=p&&S.se.copas[p.c];
        const ko=c&&(c.ko||[]).some(R=>R&&R.ties.some(x=>!x.w&&!x.bye&&(x.a===t&&x.b===p.r||x.b===t&&x.a===p.r)))&&!(c.def.llavesIV&&!p.ida);
        if(ko){const v=pvSolo;window.pvSolo=pvSolo;TV=1;render();return[p.c,nomComp(p.c),i,!!p.ida,JSON.stringify(p.ida||0)];}
        pvSolo(p);ui.pvf=pvCierra();pvSigue();}return 'nada';}'''.replace('TV=1;',''));print(r)
    await pg.wait_for_timeout(300);await f('previa')
    # termina el partido y se fuerza el empate (en la vuelta, el global)
    print(await ev(r'''()=>{const p=pvA();pvSolo(p);const g=p.ida;p.go=[];if(g){p.gm=1+Math.max(0,g[1]-g[0]);p.gr=1+Math.max(0,g[0]-g[1]);}else p.gm=p.gr=1;p.loc?0:0;return[p.gm,p.gr,p.loc]}'''))
    await ev("()=>{accion?0:0}") if False else None
    await pg.evaluate("()=>{window.__q=[];window.__c=0;window.requestAnimationFrame=f=>{__q.push(f);return 1};window.__p=()=>{__c+=20;const q=__q;__q=[];q.forEach(f=>f(__c));}}")
    await pg.evaluate("()=>{const b=document.createElement('button');b.dataset.act='pvYa';b.id='zz';b.style.cssText='position:fixed;z-index:99;left:0;top:40%';document.querySelector('.ptd').append(b);}");await pg.click('#zz')
    await pg.wait_for_selector('.tn-q b')
    n=0;x=0
    while n<1300 and x<45:
        await pg.evaluate("()=>{__p();__p()}");await pg.screenshot(path=f'/tmp/fil/{n:04d}.jpg',type='jpeg',quality=88);n+=1
        if await ev("()=>document.querySelector('.jv-fin')?1:0"): x+=1
    print('cuadros',n)
""",'URU','sudamerica'))
