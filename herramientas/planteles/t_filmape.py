import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    import os,shutil;shutil.rmtree('/tmp/fpe',True);os.makedirs('/tmp/fpe');await pg.set_viewport_size({'width':844,'height':390})
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');for(let i=0;i<14&&!pvAbrir();i++)jugarFecha();pvSolo(pvA());pvTermina();if(ui.pvf)pvSigue();ui.rev=null;for(let i=0;i<14&&!pvAbrir();i++)jugarFecha();mjCarga();render()}");await pg.click('[data-act=pvIr]')
    await ev("()=>{const p=pvA();p.min=30;p.tk=30;PE_GOL=1;PE_AT=0;PE_TI=0;window.__o=pvTasas;}")
    # reloj propio: todo avanza de a 40 ms
    n=0;f=0;v=0
    for i in range(400):
        await pg.wait_for_timeout(40)
        if await ev("()=>{if(PE_X)return 1;const p=pvA();p.ti[0]=p.ti[0];return 0}"): break
    await pg.evaluate("()=>{window.__q=[];window.__c=performance.now();window.requestAnimationFrame=f=>{__q.push(f);return 1};window.__p=()=>{__c+=20;const q=__q;__q=[];q.forEach(f=>f(__c));}}")
    for i in range(330):
        a=await ev("()=>!!PE_X");await pg.evaluate("()=>{__p();__p()}");await pg.screenshot(path='/tmp/fpe/%04d.jpg'%n,type='jpeg',quality=88);n+=1
        if not a: f+=1
        if f>38: break
    print('cuadros',n)
""",'URU','sudamerica'))
