# Los convocados y la energía, con toques: cambiar dos, un lesionado, vender a uno, una partida vieja sin banco, 20 fechas y un suplente que entra. python3 t_conv.py [ANCHOxALTO]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));MAL=[]
def ve(n,ok,x=''):
    print('  '+('bien' if ok else 'MAL '),n,x if not ok or x else '')
    if not ok: MAL.append(n)
EST="()=>{const m=S.mc,T=[...m.on,...m.bco];return{on:m.on.slice(),bco:m.bco.slice(),rep:new Set(T).size!==T.length,fan:T.some(k=>!k||!mcJ(k)),arq:m.bco.filter(k=>mcJ(k)&&mcJ(k)[2]==='P').length+(cvCon(()=>mcL().some(j=>j[2]==='P'&&!m.on.includes(jk(j))&&!mcNo(jk(j))))?0:9),no:cvCon(()=>T.filter(k=>mcNo(k)).length),n:mcL().length}}"
# nada cortado contra la cancha ni encimado (apellidos, chapas y barritas), y los toques de 44 o más
CAN="""()=>{const o=[],C=document.querySelector('.cv .cancha').getBoundingClientRect(),q=[...document.querySelectorAll('.cv .ju')].map(b=>['.cam','.jn','.jv','.ener'].map(s=>{const e=b.querySelector(s);if(!e)return null;let r=e.getBoundingClientRect();if(s==='.jn'){const g=document.createRange();g.selectNodeContents(e);r=g.getBoundingClientRect();}return[s,b.querySelector('.jn').textContent,r];}).filter(Boolean));
q.forEach((L,i)=>L.forEach(([s,n,r])=>{if(r.left<C.left+1||r.right>C.right-1||r.top<C.top+1||r.bottom>C.bottom-1)o.push('cortado '+n+' '+s+' '+[r.left-C.left,C.right-r.right,r.top-C.top,C.bottom-r.bottom].map(Math.round));for(let k=i+1;k<q.length;k++)for(const[s2,n2,z]of q[k]){const w=Math.min(r.right,z.right)-Math.max(r.left,z.left),h=Math.min(r.bottom,z.bottom)-Math.max(r.top,z.top);if(w>1.5&&h>1.5&&!(s==='.cam'&&s2==='.cam'&&w<6))o.push('encima '+n+s+' / '+n2+s2+' '+Math.round(w)+'x'+Math.round(h));}}));
for(const b of document.querySelectorAll('.cv button')){const r=b.getBoundingClientRect();if(r.width<44||r.height<43.5)o.push('chico '+b.textContent.slice(0,12)+' '+Math.round(r.width)+'x'+Math.round(r.height));}
for(const e of document.querySelectorAll('.cv-j .jn,.cv-a .jn,.cv-a small,.cv-de')){const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect(),c=e.closest('button,section').getBoundingClientRect();if(r.left<c.left-1||r.right>c.right+1||r.bottom>c.bottom+1)o.push('se sale '+e.textContent+' '+Math.round(r.width)+' en '+Math.round(c.width));}
const D=document.documentElement;if(D.scrollHeight>innerHeight||D.scrollWidth>innerWidth)o.push('la página se desliza '+D.scrollHeight+' '+D.scrollWidth);return o}"""
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();mjArranca(S.mjN.of.find(t=>/Wanderers/.test(nombre(t)))||S.mjN.of[0]);S.jug[S.mc.club]=S.jug[S.mc.club].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.config.ritmo='todos';S.mc.can=null;S.mc.hasta=2029;S.mc.plata=6e6;canIni();canSubir(S.mc.can.sort((a,b)=>b.j[5]-a.j[5])[0]);delete S.mc.bco;mcMejores();for(let i=0;i<9;i++)jugarFecha();delete S.mc.bco;delete S.mc.bcx;delete S.mc.mano;S=normalizar(JSON.parse(partidaTxt()));PLANT.clear();ui.rev=null;ui.tab='mcSem';render()}")
    ju=lambda i:pg.click(f'.cv [data-act=mcJu][data-v="{i}"]')
    async def toca(k): await pg.evaluate("k=>[...document.querySelectorAll('.cv [data-act=mcSup]')].find(b=>b.dataset.v===k).click()",k)
    print('partida vieja');await pg.click('#tabs [data-v=mcEq]');e=await ev(EST);ve('se arma solo',len(e['bco'])==min(12,e['n']-11-await ev("()=>cvCon(()=>mcL().filter(j=>mcNo(jk(j))).length)")) and not e['rep'] and not e['fan'],[len(e['bco']),e['n']]);ve('con un arquero',e['arq']>=1)
    await foto('conv1')
    print('cambiar dos');a=await ev(EST);await ju(9);ve('queda marcado',await ev("()=>document.querySelectorAll('.cv .sel').length")==1);await foto('conv2');await pg.click('.cv-j button >> nth=5');b=await ev(EST);ve('cancha y banco',b['on'][9]==a['bco'][5] and b['bco'][5]==a['on'][9])
    await ju(6);await ju(7);d=await ev(EST);ve('dos de la cancha',d['on'][6]==b['on'][7] and d['on'][7]==b['on'][6])
    # el que quedó afuera y puede jugar; si el plantel es corto, se agrega uno
    await ev("()=>{const L=S.jug[S.mc.club],j=L.find(j=>j[2]==='M').slice();while(cvCon(()=>mcL().filter(x=>!mcNo(jk(x))).length)<25){const n=j.slice();n[0]='Prueba Suelto'+L.length;n[1]=70+L.length%20;n[5]=48;n[12]=''+(4+L.length%3);L.push(n);}PLANT.clear();render()}")
    af=await ev("()=>cvCon(()=>mcL().map(jk).filter(k=>!S.mc.on.includes(k)&&!S.mc.bco.includes(k)&&!mcNo(k)))");await toca(d['bco'][3])
    while await ev("k=>0") if False else not await pg.evaluate("k=>[...document.querySelectorAll('.cv-a button')].some(b=>b.dataset.v===k)",af[0]): await pg.click('.cv-a .mas')
    await toca(af[0]);f=await ev(EST);ve('banco y afuera',f['bco'][3]==af[0] and d['bco'][3] not in f['bco'])
    arq=await ev("()=>S.mc.bco.find(k=>mcJ(k)[2]==='P')");af=await ev("()=>cvCon(()=>mcL().filter(j=>j[2]!=='P').map(jk).filter(k=>!S.mc.on.includes(k)&&!S.mc.bco.includes(k)&&!mcNo(k)))");un=await ev("()=>cvCon(()=>mcL().filter(j=>j[2]==='P'&&!S.mc.on.includes(jk(j))&&!mcNo(jk(j))).length)")
    await toca(arq) if arq else None;await pg.evaluate("k=>__t('cvToca')(k)",af[0]);await ev("()=>render()");g=await ev(EST);ve('no deja el banco sin arquero',g['arq']>=1,[un,await ev("()=>ui.cvN")]);await foto('conv3');await ev("()=>{ui.mcSel=null;ui.cvN='';render()}")
    print('un lesionado');les=await ev("()=>{const k=S.mc.bco[4];S.mc.les[k]=S.se.fecha+4;const s=S.mc.on[8];delete S.mc.en[s];S.mc.fal=[];S.mc.sus={[pvComp()+'~'+s]:1};window.__k=[k,s];render();return[k,s]}");h=await ev(EST);ve('salen de la lista y entran otros',h['no']==0 and les[0] not in h['bco'] and les[1] not in h['on'] and len(h['bco'])==len(g['bco']),[len(g['bco']),len(h['bco']),h['no']])
    await pg.evaluate("k=>__t('cvToca')(k)",les[0]);await ev("()=>render()");ve('no se puede elegir',await ev("()=>ui.mcSel==null&&/vuelve en/.test(ui.cvN)"),await ev("()=>ui.cvN"));await pg.click('.cv-a .mas') if await pg.query_selector('.cv-a .mas') else None;await foto('conv4')
    await pg.evaluate("k=>__t('cvToca')(k)",les[1]);ve('ni un suspendido',await ev("()=>ui.mcSel==null&&/suspendido/.test(ui.cvN)"))
    await ev("()=>{delete S.mc.les[window.__k[0]];S.mc.sus={};mcVuelven();render()}");h=await ev(EST);ve('se curó y vuelve al banco',les[0] in h['bco'] and les[1] in h['on'],[les[0] in h['bco'],les[1] in h['on']])
    print('vender a uno');v=await ev("()=>{const a=S.mc.on[5],b=S.mc.bco[6];const L=S.jug[S.mc.club];for(const k of[a,b])L.splice(L.findIndex(j=>jk(j)===k),1);PLANT.clear();mcMejores(true);render();return[a,b]}");h=await ev(EST);ve('los reemplaza y nada más',not h['fan'] and not h['rep'] and not set(v)&set(h['on']+h['bco']) and len(h['bco'])==12)
    print('la formación');fo=await ev(EST)
    for x in ('4-4-2','4-2-3-1','3-5-2','5-3-2','4-3-3'):
        await pg.click('[data-act=cvFor]')
        if x=='4-4-2': await foto('conv5')
        await pg.click(f'[data-act=mcFor][data-v="{x}"]');h=await ev(EST);r=await ev(CAN);ve(x,set(h['on']+h['bco'])==set(fo['on']+fo['bco']) and not r and not h['rep'],r)
    print('todos los clubes, para los apellidos');r=await ev("()=>{const o={},g=S.mc.club,F=%s;let n=0;for(const l of ligas().filter(l=>l.tier===1))for(const t of l.teams){if(!S.jug[t]||S.jug[t].length<18)continue;S.mc.club=t;S.mc.on=[];S.mc.bco=null;S.mc.f=Object.keys(FORMAS)[n++%%5];mcMejores();render();for(const x of F())(o[x.split(' ')[0]]=o[x.split(' ')[0]]||[]).push(S.mc.f+' '+x);}S.mc.club=g;S.mc.on=[];S.mc.bco=null;mcMejores();render();return[n,Object.fromEntries(Object.entries(o).map(([k,v])=>[k,[v.length,...v.slice(0,6)]]))]}"%CAN);ve('sin apellidos cortados ni encimados en %d clubes'%r[0],not r[1],r[1])
    print('que la arme el ayudante');await pg.click('[data-act=mcAuto]');h=await ev(EST);ve('banco completo',len(h['bco'])==min(12,await ev("()=>cvCon(()=>mcL().filter(j=>!mcNo(jk(j))).length)-11")) and h['arq']>=1 and not h['rep'],[len(h['bco']),h['arq']]);print('    pibes en el banco',await ev("()=>S.mc.bco.filter(canDeAca).length"));await foto('conv6')
    print('un partido');a=await ev(EST)
    await ju(8);await pg.click('.cv-j button >> nth=7');b=await ev(EST);await ev("()=>{S.mc.en[S.mc.on[8]]=48;}")
    await pg.click('[data-act=jugar]');await foto('conv-previa');ve('juega el que pusiste, aunque esté cansado',await ev("()=>pvA().on[8]===%s"%repr(b['on'][8]).replace("'",'"') if False else "()=>pvA().on[8]===S.mc.on[8]&&S.mc.mano===mcTanda()") and (await ev(EST))['on'][8]==b['on'][8])
    ve('barritas en la previa',await ev("()=>document.querySelectorAll('.pre .ener').length")==11);await ev("()=>{const p=pvA();p.st='viv';p.pa=1;pvCon(()=>{while(p.min<62){p.les=[];pvMin(p);}});render()}");await foto('conv-vivo');print('    energía al minuto 62',await ev("()=>pvA().on.filter(Boolean).map(k=>pvPiernas(pvA(),k))"))
    await pg.click('[data-act=pvCam]');ve('solo el banco puede entrar',await ev("()=>{const p=pvA(),L=[...document.querySelectorAll('.cb')].map(b=>b.dataset.v);return L.length===p.bco.length&&L.every(k=>p.bco.includes(k))}"));ve('barritas en los cambios',await ev("()=>document.querySelectorAll('.cb .ener').length===document.querySelectorAll('.cb').length&&document.querySelectorAll('.cam2 .ju .ener').length>=9"))
    i=await ev("()=>pvA().on.findIndex((k,i)=>i>4&&k)");await pg.click(f'.cam2 [data-act=pvS][data-v="{i}"]');await foto('conv-cambios');k=await ev("()=>document.querySelector('.cb:not(:disabled)').dataset.v");await pg.click('.cb:not(:disabled)');await pg.click('[data-act=pvNo]');ve('entró el suplente',await pg.evaluate("k=>__t('pvA')().on.includes(k)",k) and await ev("()=>pvA().cam")==4)
    fin=await ev("()=>{const p=pvA();pvSolo(p);const v=Object.fromEntries(p.on.filter(Boolean).map(k=>[k,pvPiernas(p,k)])),q=p.on.filter(k=>k&&p.en[k]===0),t0=q.map(k=>mcEn(k)-v[k]);window.__v=v;ui.pvf=pvCierra();render();return t0}");print('    gastaron',fin)
    await pg.click('[data-act=pvSeg]');await pg.wait_for_timeout(200)
    print('20 fechas');mal=[]
    for n in range(20):
        if await ev("()=>S.se.fin"): break
        await pg.click('#tabs [data-v=mcEq]')
        if n%4==1: await ju(10);await pg.click('.cv-j button >> nth=7')
        if not await pg.query_selector('.top [data-act=jugar]'): break
        await pg.click('.top [data-act=jugar]')
        if await pg.query_selector('[data-act=pvYa]'):
            q=await ev("()=>{const p=pvA();return[p.on.filter(Boolean).length,p.bco.length,p.bco.some(k=>p.on.includes(k)),p.bco.some(k=>pvCon(()=>mcNo(k))),p.bco.some(k=>mcJ(k)[2]==='P')||!pvCon(()=>mcL().some(j=>j[2]==='P'&&!p.on.includes(jk(j))&&!mcNo(jk(j))))]}")
            if q[0]!=11 or q[2] or q[3] or not q[4]: mal.append(q)
            await pg.click('[data-act=pvYa]');await pg.click('[data-act=pvSeg]')
        await pg.wait_for_timeout(60);await ev("()=>{ui.rev=null;render()}");await pg.click('#tabs [data-v=mcEq]');h=await ev(EST)
        if h['rep'] or h['fan'] or h['no'] or not h['arq'] or len(h['bco'])>12: mal.append(h)
    ve('siempre 11 y banco sanos',not mal,mal[:2]);print('    van',await ev("()=>[S.se.fecha,S.mc.bal]"),'energía',await ev("()=>S.mc.on.map(k=>mcEn(k))"));await foto('conv7');r=await ev(CAN);ve('nada cortado',not r,r)
    await pg.click('#tabs [data-v=mcSem]');await foto('conv-semana')
    print('BIEN' if not MAL else 'MAL: '+', '.join(MAL))
corre(c,W,H)
