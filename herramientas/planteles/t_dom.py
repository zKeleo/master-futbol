import sys,re;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();ui.rev=null;ui.tab='mcSem';render()}")
    def cor(h):
        h=re.sub(r'<svg.*?</svg>','<svg/>',h,flags=re.S);h=re.sub(r'src="data:[^"]+"','src=D',h);h=re.sub(r' (aria-label|decoding|onerror|style|alt)="[^"]*"','',h);return h
    print('TOP',cor(await pg.inner_html('#top'))[:900]);print('TABS',cor(await pg.inner_html('#tabs'))[:260])
    for t,n in [('mcSem',1500),('mcEq',1500),('mcMerc',1500),('ligas',4200),('mcCan',1500),('mcClub',1200)]:
        await pg.click(f'[data-act=tab][data-v={t}]');await pg.wait_for_timeout(200);print('\\n##',t,cor(await pg.inner_html('#vista'))[:n])
""",'URU','sudamerica'))
