import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<3;i++)jugarFecha();ui.rev=null}")
    for x in await ev("()=>ligas().map(l=>{const n=l.teams.length,z=zonas(l.id,n,l.teams);return l.name+' '+l.p+' ('+n+'): '+z.ley.map(x=>x[1]+' '+x[0].slice(6,-1)+' x'+z.z.filter(q=>q===x[0]).length).join('; ')+'  sin color '+z.z.filter(q=>!q).length})"): print(x)
    await ev("()=>{const l=ligas().find(l=>l.p==='ITA'&&l.tier===1);if(l){ui.liga=l.id;ui.pais='ITA';}ui.tab='ligas';ui.rev=null;render();document.querySelectorAll('.t tbody tr').forEach((r,i)=>{if(i===2||i===9||i===17)r.classList.add('ult')})}");await pg.wait_for_timeout(300)
    st=await pg.context.storage_state(indexed_db=True) if False else None
    cdp=await pg.context.new_cdp_session(pg)
    from PIL import Image
    for w,h,d in ((844,390,3),(1100,900,1),(1280,800,1.5),(915,412,2.625),(1366,768,1.25),(800,360,2)):
        await cdp.send('Emulation.setDeviceMetricsOverride',{'width':w,'height':h,'deviceScaleFactor':d,'mobile':False});await pg.wait_for_timeout(250)
        for q in (2,9):
            await ev("()=>document.querySelectorAll('.t tbody tr')[%d].scrollIntoView({block:'center'})"%q);await pg.wait_for_timeout(80)
            x,y,al,z=await ev("()=>{const r=document.querySelectorAll('.t tbody tr')[%d],b=r.children[0].getBoundingClientRect();return[b.right,b.top+b.height*.8,b.height,r.children[0].style.cssText]}"%q)
            f=f'/home/claude/ref/tab-{w}-{q}.png';import base64
            open(f,'wb').write(base64.b64decode((await cdp.send('Page.captureScreenshot',{'format':'png'}))['data']))
            m=Image.open(f).convert('RGB');yy=int(y*d);print(w,d,q,'colores a la derecha del puesto:',sorted({m.getpixel((c,yy)) for c in range(int((x-1.5)*d),int((x+5)*d))}))
            m.crop((int((x-45)*d),int((y-60)*d),int((x+200)*d),int((y+45)*d))).resize((735,315)).save(f)
""",'ITA' if len(sys.argv)<2 else sys.argv[1],'europa' if len(sys.argv)<3 else sys.argv[2]))
