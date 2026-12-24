# Penales en medio del partido: cuentas y pantalla en Mi club
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));P='/tmp/pe2-'
exec(arma("""    await pg.set_viewport_size({'width':W,'height':H})
    print(await ev(r'''()=>{const o={n:0,gm:0,gr:0,pe:0,pg:0,dob:0,mal:0};for(let i=0;i<14&&!pvAbrir();i++)jugarFecha();const base=JSON.stringify(pvA());
      for(let i=0;i<3000;i++){S.mc.pv=JSON.parse(base);const p=S.mc.pv;p.a=p.a;p.po=i/1000;pvSolo(p);o.n++;o.gm+=p.gm;o.gr+=p.gr;const G={};for(const g of p.go){G[g[2+1]]=(G[g[3]]||0)+1;}for(const k in G)if(G[k]>1)o.dob++;if(p.go.filter(g=>!g[0]).length!==p.gm||p.go.filter(g=>g[0]).length!==p.gr||p.pe||p.pd)o.mal++;for(const e of p.ev)if(/penal/.test(e[3])){o.pe++;if(e[1]==='gol')o.pg++;}}
      S.mc.pv=JSON.parse(base);return JSON.stringify([o,(o.gm/o.n).toFixed(3),(o.gr/o.n).toFixed(3),'penales por partido '+(o.pe/o.n).toFixed(2),'adentro '+(o.pg/o.pe).toFixed(2)])}'''))
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');PE_GOL=1;PE_AT=.6;PE_TI=.4;render()}")
    await pg.click('[data-act=pvIr]');n=0;v=set();ult=''
    for i in range(900):
        await pg.wait_for_timeout(60)
        s=await ev("()=>{const p=pvA();return{pe:!!(PE_X),d:PE_X&&PE_X.x&&PE_X.x.d,que:p&&p.pe&&p.pe.que,e:p&&p.pe&&p.pe.e,m:p&&p.min,fin:!p,pa:p&&p.pa,t:PE_X&&PE_X.x&&PE_X.x.t,fg:!!document.querySelector('.fg'),marca:(document.querySelector('.ptd.viv .pt-r b')||{}).textContent}}")
        if s['fin']: break
        if s['pe']:
            if n==0 and s['t'] and s['t']>.5: await pg.screenshot(path=P+'a.png');n=1
            if s['d'] and (str(s['que'])+str(s['e'])) not in v: v.add(str(s['que'])+str(s['e']));await pg.wait_for_timeout(500);await pg.screenshot(path=P+'b.png');n=2;ult=s['marca']
        elif s['fg'] and n==2: n=3;await pg.wait_for_timeout(400);await pg.screenshot(path=P+'c.png');print('marca antes',ult,'después',await ev("()=>document.querySelector('.ptd.viv .pt-r b').textContent"))
        if s['pa'] and await pg.query_selector('[data-act=pvPau].prim'): await pg.click('[data-act=pvPau].prim')
        if await pg.query_selector('[data-act=pvNo]'): await pg.click('[data-act=pvNo] >> nth=0')
    print(v,s,await ev("()=>ui.pvf&&[ui.pvf.gm,ui.pvf.gr,ui.pvf.ev.filter(e=>/penal/.test(e[3])).map(e=>mTx(e[0])+' '+e[3].replace(/<.?b>/g,''))]"));await pg.wait_for_timeout(400);await pg.screenshot(path=P+'d.png')
""",'URU','sudamerica'))
