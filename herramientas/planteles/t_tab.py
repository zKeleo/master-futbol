import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<3;i++)jugarFecha();ui.rev=null}")
    for x in await ev("()=>ligas().map(l=>{const n=l.teams.length,z=zonas(l.id,n,l.teams);return l.name+' '+l.p+' ('+n+'): '+z.ley.map(x=>x[1]+' '+x[0].slice(6,-1)+' x'+z.z.filter(q=>q===x[0]).length).join('; ')+'  sin color '+z.z.filter(q=>!q).length})"): print(x)
    await ev("()=>{const l=ligas().find(l=>l.p==='ITA'&&l.tier===1);if(l){ui.liga=l.id;ui.pais='ITA';}ui.tab='ligas';ui.rev=null;render();document.querySelectorAll('.t tbody tr').forEach((r,i)=>{if(i===2||i===9||i===17)r.classList.add('ult')})}");await pg.set_viewport_size({'width':1100,'height':900});await pg.wait_for_timeout(300);await pg.screenshot(path='/home/claude/ref/tab.png')
""",'ITA' if len(sys.argv)<2 else sys.argv[1],'europa' if len(sys.argv)<3 else sys.argv[2]))
